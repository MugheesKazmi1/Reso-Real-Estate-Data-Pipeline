import psycopg2

host =  "host.docker.internal"
username = "postgres"
database = "Spark_API_Db"
password = "password"
port = "5432"


def Db_Connect():
    try:
        conn = psycopg2.connect(
        dbname = database,
        host = host,
        user = username,
        password = password,
        port = port,
        )

        cursor = conn.cursor()
        conn.commit()
        print("Connection successfull !")

    except Exception as e:
        print("Connection Failed!")

    return cursor,conn

