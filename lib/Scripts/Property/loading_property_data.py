from psycopg2.extras import execute_values
import pandas as pd

def CreatingPropertyTable(df_property,cursor,conn):
    property_Columns = df_property.columns[:1200]
    create_table = f"""
    CREATE TABLE IF NOT EXISTS pre_stage_schema."Pre_Stage_Property_Table"(
    {', '.join([f'"{col}" TEXT' for col in property_Columns])}
    )
    """
    cursor.execute(create_table)
    conn.commit()
    print("Property table created successfully !!",flush=True)


def InsertingPropertyData(df_property,cursor,conn):
    df_property = df_property.where(pd.notnull(df_property),None)

    columns = list(df_property.columns[:1200])
    values = [tuple(row[:1200]) for row in df_property.to_numpy()]
    
    #update_cols = ", ".join([f'"{col}" = EXCLUDED."{col}"' for col in columns]) 

    inser_query = f"""
    Insert into pre_stage_schema."Pre_Stage_Property_Table"({','.join([f'"{col}"' for col in columns])})
    VALUES %s;
    """
    
    execute_values(cursor,inser_query,values)
    conn.commit()
    print("Property data added successfully",flush=True)



def UpsertOnSilverTableProperty(cursor, conn):
    query_for_column_names = """
        SELECT column_name
        FROM information_schema.columns
        WHERE table_name = 'Pre_Stage_Property_Table' 
        AND table_schema = 'pre_stage_schema';
    """
    cursor.execute(query_for_column_names)
    raw_cols = cursor.fetchall()
    

    columns = [f'"{row[0]}"' for row in raw_cols]
    all_cols_string = ', '.join(columns)
    
    update_set = ", ".join([
        f"{col} = EXCLUDED.{col}" 
        for col in columns 
        if col.lower() != '"listingid"'
    ])
    
    upsert_sql = f"""
        INSERT INTO public.property ({all_cols_string})
        SELECT {all_cols_string} 
        FROM pre_stage_schema."Pre_Stage_Property_Table"
        ON CONFLICT ("ListingId") 
        DO UPDATE SET {update_set}
        WHERE EXCLUDED."ModificationTimestamp" > public.property."ModificationTimestamp";
    """
    
    try:
        cursor.execute(upsert_sql)
        conn.commit()
        print("Upsert to Silver Property Table successful!")
    except Exception as e:
        conn.rollback()
        print(f"Upsert failed: {e}")


