import requests
import psycopg2
from datetime import timedelta,datetime,timezone

def RecentRecordTimeOffice(cursor):
    try:
        cursor.execute("""
    Select last_run_time from public.etl_metadata;
    """)
        result = cursor.fetchone()
        if result[0] and result:
            last_run_time = result[0]

            safe_time = last_run_time - timedelta(minutes=15)
            return safe_time.strftime("%Y-%m-%dT%H:%M:%SZ")
    except psycopg2.errors.UndefinedTable:
        cursor.connection.rollback() 
        print("Property table not found. Starting initial sync...",flush=True)
        now_time = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


    return now_time


def Office_Data_fetch(last_sync_date):
    url = 'https://replication.sparkapi.com/Reso/OData/Office'
    headers = {
        'authorization' : '',
        'accept' : 'application/json'
    }
    params = {
        '$top' : 100,
        '$filter' : f"ModificationTimestamp ge {last_sync_date}",
        '$orderby':'ModificationTimestamp desc'
    }
    response = requests.get(url,headers=headers,params=params)

    if response.status_code==200:
        data = response.json()
        print("office data fetching was succesfull ! ",flush=True)
        return data['value']
    else:
        print(f"Office data fetching failed !{response.status_code}",flush=True)
        print(f"Server Message: {response.text}",flush=True)
