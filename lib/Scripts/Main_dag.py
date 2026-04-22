import pandas as pd
from airflow.decorators import dag,task
from datetime import datetime,timedelta

from ResoAPI.lib.Scripts.Members.members_data import Memebers_Data_fetch,RecentRecordTimeMembers
from ResoAPI.lib.Scripts.Office.office_data import Office_Data_fetch,RecentRecordTimeOffice
from ResoAPI.lib.Scripts.Property.property_data import Property_Data_fetch,RecentRecordTimeProperty
from ResoAPI.lib.Scripts.Members.loading_members_data import CreateTableMembers,InsertingMembers,UpsertOnSilverTableMembers
from ResoAPI.lib.Scripts.Office.loading_office_data import CreateTableOffice,InseritngOfficeData,UpsertOnSilverTableOffice
from ResoAPI.lib.Scripts.Property.loading_property_data import CreatingPropertyTable,InsertingPropertyData,UpsertOnSilverTableProperty
from ResoAPI.lib.utils.utils import AlterTableIfNewColumns,updating_last_run_time,Truncate_Table,UpdateETLMetadata
from ResoAPI.lib.Db.Db_Connection import Db_Connect


@dag(
        dag_id = "RESO_API_MAIN_DAG_THREE_LAYER_4",
        schedule="@daily",
        start_date = datetime(2026,1,1),
        catchup = False,
)
def Main_Dag_ETL():

    @task
    def ETL_PIPELINE():

        cursor,conn = Db_Connect()
        
        #CDC FUNCTIONS
        RecentDateProperty = RecentRecordTimeProperty(cursor)
        RecentDateOffice = RecentRecordTimeOffice(cursor)
        RecentDateMembers = RecentRecordTimeMembers(cursor)

        #FETCHING FUNCTIONS
        members = Memebers_Data_fetch(RecentDateMembers)
        Office = Office_Data_fetch(RecentDateOffice)
        Property = Property_Data_fetch(RecentDateProperty)

        #SMALL DATAFRAME TRANSFORMATIONS
        df_office = pd.DataFrame(Office)
        df_office = df_office.loc[:, ~df_office.columns.str.startswith('@')]
        df_office = df_office.loc[:, ~df_office.columns.str.contains('@|Core.Permissions')]

        df_property = pd.DataFrame(Property)
        df_property = df_property.loc[:, ~df_property.columns.str.startswith('@')]
        df_property = df_property.loc[:, ~df_property.columns.str.contains('@|Core.Permissions')]

        df_member = pd.DataFrame(members)
        df_member = df_member.loc[:, ~df_member.columns.str.startswith('@')]
        df_member = df_member.loc[:, ~df_member.columns.str.contains('@|Core.Permissions')]


        #REDUCING COLUMN NAME SIZE FOR PROPERTY TABLE/DATAFRAME
        df_property.columns = [col[:63] for col in df_property.columns]
        df_property = df_property.loc[:, ~df_property.columns.duplicated(keep='first')]


        #CREATING STAGING TABLES : PROPERTY,MEMBERS,OFFICE
        CreateTableMembers(df_member,cursor,conn)
        CreateTableOffice(df_office,cursor,conn)
        CreatingPropertyTable(df_property,cursor,conn)

        #CHECKING DATFRAME SIZE(ROWS,COLUMNS)
        print("Shape of office dataframe is : " ,df_office.shape,flush=True)
        print("Shape of member dataframe is : " ,df_member.shape,flush=True)
        print("Shape of property dataframe is : " , df_property.shape,flush=True)

        #ALTERING TABLES IF NEW COLUMNS EXISTS IN CDC
        AlterTableIfNewColumns(df_member,"Pre_Stage_Members_Table",cursor,conn)
        AlterTableIfNewColumns(df_property,"Pre_Stage_Property_Table",cursor,conn)
        AlterTableIfNewColumns(df_office,"Pre_Stage_Office_Table",cursor,conn)
        
        #INSERTING DATA INTO STAGING TABLES
        InsertingMembers(df_member,cursor,conn)
        InseritngOfficeData(df_office,cursor,conn)
        InsertingPropertyData(df_property,cursor,conn)


    @task
    def UpsertOnSilverTableTask():
        
        cursor,conn = Db_Connect()
        UpsertOnSilverTableMembers(cursor,conn)
        UpsertOnSilverTableOffice(cursor,conn)
        UpsertOnSilverTableProperty(cursor,conn)
        conn.close()

    @task
    def updating_last_run_time():
        
        cursor,conn = Db_Connect()
        UpdateETLMetadata("Pre_Stage_Property_Table","RESO_API_PIPELINE",cursor,conn)

        conn.close()

    """def InsertSilverPropertiesData():
        with open("sql/silver/DML_Silver_Properties.sql", "r") as file:
            query = file.read()
        cursor.execute(query)
        conn.commit()

    def InsertSilverMembersData():
        with open("sql/silver/DML_Silver_members.sql", "r") as file:
            query = file.read()
        cursor.execute(query)
        conn.commit()

    def InsertSilverOfficeData():
        with open("sql/silver/DML_Silver_office.sql" , "r") as file:
            query = file.read()
        cursor.execute(query)
        conn.commit()"""
    
    ETL_PIPELINE() >> UpsertOnSilverTableTask() >> updating_last_run_time()

Main_Dag_ETL()
