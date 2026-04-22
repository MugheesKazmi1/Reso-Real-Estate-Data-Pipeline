from psycopg2.extras import execute_values
import pandas as pd


def CreateTableOffice(df_office,cursor,conn):
    office_columns = df_office.columns

    create_table_query = f"""
CREATE TABLE IF NOT EXISTS pre_stage_schema."Pre_Stage_Office_Table" (
    {', '.join([f'"{col}" TEXT' for col in office_columns])}
);
"""
    cursor.execute(create_table_query)
    conn.commit()
    print('Office Table has been created',flush=True)

def InseritngOfficeData(df_office,cursor,conn):
    df_office = df_office.where(pd.notnull(df_office),None)
    columns = list(df_office.columns)
    values = [tuple(row) for row in df_office.to_numpy()]
    #update_cols = ", ".join([f'"{col}" = EXCLUDED."{col}"' for col in columns]) 
    inser_query = f"""
    Insert into pre_stage_schema."Pre_Stage_Office_Table" ({','.join([f'"{col}"' for col in columns])})
    VALUES %s
    """
    execute_values(cursor,inser_query,values)
    conn.commit()
    print("Office data added successfully",flush=True)


def UpsertOnSilverTableOffice(cursor, conn):
    query_for_column_names = """
        SELECT column_name
        FROM information_schema.columns
        WHERE table_name = 'Pre_Stage_Office_Table' 
        AND table_schema = 'pre_stage_schema';
    """
    cursor.execute(query_for_column_names)
    raw_cols = cursor.fetchall()
    
    if not raw_cols:
        print("Error: No columns found for Pre_Stage_Office_Table!")
        return

    columns = [f'"{row[0]}"' for row in raw_cols]
    all_cols_string = ', '.join(columns)
    
    update_set = ", ".join([
        f"{col} = EXCLUDED.{col}" 
        for col in columns 
        if col.lower() != '"officemlsid"'
    ])
    
    upsert_sql = f"""
        INSERT INTO public.office ({all_cols_string})
        SELECT {all_cols_string} 
        FROM pre_stage_schema."Pre_Stage_Office_Table"
        ON CONFLICT ("OfficeMlsId") 
        DO UPDATE SET {update_set}
        WHERE EXCLUDED."ModificationTimestamp" > public.office."ModificationTimestamp";
    """
    
    try:
        cursor.execute(upsert_sql)
        conn.commit()
        print("Upsert to Silver Office Table successful!")
    except Exception as e:
        conn.rollback()
        print(f"Upsert failed: {e}")




