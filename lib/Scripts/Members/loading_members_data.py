from psycopg2.extras import execute_values
import pandas as pd

def CreateTableMembers(df_member,cursor,conn):
    memeber_columns = df_member.columns

    create_table_query = f"""
CREATE TABLE IF NOT EXISTS pre_stage_schema."Pre_Stage_Members_Table" (
    {', '.join([f'"{col}" TEXT' for col in memeber_columns])}
);
"""
    cursor.execute(create_table_query)
    conn.commit()
    print('Pre Staging Members Table has been created',flush=True)


def InsertingMembers(df_member,cursor,conn):
    df_member = df_member.where(pd.notnull(df_member),None)
    columns = list(df_member.columns)
    values = [tuple(row) for row in df_member.to_numpy()]
    #update_cols = ", ".join([f'"{col}" = EXCLUDED."{col}"' for col in columns]) 
    insert_query = f"""
INSERT INTO pre_stage_schema."Pre_Stage_Members_Table"({', '.join([f'"{col}"' for col in columns])})
VALUES %s;
"""
    execute_values(cursor, insert_query, values)
    conn.commit()
    print("member Data added succes",flush=True)

def UpsertOnSilverTableMembers(cursor, conn):
    # 1. Get the columns from the correct schema
    query_for_column_names = """
        SELECT column_name
        FROM information_schema.columns
        WHERE table_name = 'Pre_Stage_Members_Table' 
        AND table_schema = 'pre_stage_schema';
    """
    cursor.execute(query_for_column_names)
    raw_cols = cursor.fetchall()
    
    if not raw_cols:
        print("Error: No columns found for Pre_Stage_Members_Table!")
        return

    columns = [f'"{row[0]}"' for row in raw_cols]
    all_cols_string = ', '.join(columns)
    
    update_set = ", ".join([
        f"{col} = EXCLUDED.{col}" 
        for col in columns 
        if col.lower() != '"membermlsid"'
    ])
    
    upsert_sql = f"""
        INSERT INTO public.members ({all_cols_string})
        SELECT {all_cols_string} 
        FROM pre_stage_schema."Pre_Stage_Members_Table"
        ON CONFLICT ("MemberMlsId") 
        DO UPDATE SET {update_set}
        WHERE EXCLUDED."ModificationTimestamp" > public.members."ModificationTimestamp";
    """
    
    try:
        cursor.execute(upsert_sql)
        conn.commit()
        print("Upsert to Silver Members Table successful!")
    except Exception as e:
        conn.rollback()
        print(f"Upsert failed: {e}")

