INSERT INTO bronze_layer.silveroffice (
    "Main_Office_MlsId",
    "Office_Broker_MlsId",
    "Office_Name",
    "Office_Phone",
    "Office_Fax",
    "Office_Address1",
    "Office_City",
    "Office_Postal_Code",
    "Office-Email",
    "Office_Corporate_License"
)
SELECT
    CAST("OfficeMlsId" AS VARCHAR),
    CAST("OfficeBrokerMlsId" AS VARCHAR),
    CAST("OfficeName" AS VARCHAR(255)),
    CAST("OfficePhone" AS VARCHAR(50)),
    CAST("OfficeFax" AS VARCHAR(50)),
    CAST("OfficeAddress1" AS VARCHAR(255)),
    CAST("OfficeCity" AS VARCHAR(100)),
    CAST("OfficePostalCode" AS VARCHAR(20)),
    CAST("OfficeEmail" AS VARCHAR(255)),
    CAST("OfficeCorporateLicense" AS VARCHAR(100))
FROM public.office
ON CONFLICT ("Main_Office_MlsId") DO NOTHING;
