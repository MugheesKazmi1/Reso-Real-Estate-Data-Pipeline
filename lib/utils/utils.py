
def Truncate_Table(tbl_name,cursor,conn):
    query = f'DROP TABLE  pre_stage_schema."{tbl_name}"'
    cursor.execute(query)
    conn.commit()


def AlterTableIfNewColumns(df, table_name, cursor, conn):
    cursor.execute(f"SELECT column_name FROM information_schema.columns WHERE table_name = '{table_name}' AND table_schema = 'pre_stage_schema'")
    db_cols = {row[0] for row in cursor.fetchall()}
    
    new_cols = [col for col in df.columns if col not in db_cols]
    
    if new_cols:
        print(f"Adding {len(new_cols)} new columns to {table_name}...", flush=True)
        for col in new_cols:
            try:
                cursor.execute(f'ALTER TABLE pre_stage_schema."{table_name}" ADD COLUMN "{col}" TEXT;')
                conn.commit()
            except Exception as e:
                print(f"Failed to alter table {table_name} for column {col}: {e}", flush=True)
                conn.rollback()



def updating_last_run_time(cursor,conn):
    query = f'''INSERT INTO public.etl_metadata (last_run_time)
    SELECT MAX("ModificationTimestamp"::timestamp) FROM pre_stage_schema.Pre_Stage_Property_Table;'''

    cursor.execute(query)
    conn.commit()

def UpdateETLMetadata(table_name, pipeline_name, cursor, conn):
    try:
        cursor.execute(f'SELECT MAX("ModificationTimestamp")::TIMESTAMP FROM public."{table_name}";')
        max_time = cursor.fetchone()[0]

        if max_time:
            query = """
                UPDATE public.etl_metadata 
                SET "last_run_time" = %s 
                WHERE "pipeline" = %s;
            """
            cursor.execute(query, (max_time, pipeline_name))
            conn.commit()
            print(f"Metadata Updated: Pipeline '{pipeline_name}' next sync starts from {max_time}")
        else:
            print("No new data found. Metadata timestamp remains unchanged.")
            
    except Exception as e:
        conn.rollback()
        print(f"Failed to update metadata: {e}")

