INSERT INTO bronze_layer.silverproperty(
"ListingId",
"MajorChangeType",
"Lot_Size_In_SqFeet",
"Lot_Size_In_Acres",

"Is_Basement_Full",
"Is_Basement_WalkOutAccess",
"Is_Basement_CrawlSpace",
"Is_Basement_Slab",
"Is_Basement_Partial",

"Is_Cooling_CentralAir",
"Is_Cooling_WindowUnit",

"Is_Fencing_Back",
"IsFencingChainLink",
"Is_Other_Fencing",

"Is_Fireplace_In_LivingRoom",
"Is_Fireplace_GasLog",
"Is_Fireplace_In_FamilyRoom",

"Is_Flooring_Laminate",
"Is_Flooring_Ceramic_Tile",
"Is_Flooring_Wood",
"Is_Flooring_Carpet",
"Is_Flooring_Vinyl",

"Is_Heating_ForcedAir",
"Is_Heating_Radiant",
"Is_Heating_BaseBoard",
"Is_Heating_Through_HotWater",

"Is_ListingTerm_Cash",
"Is_ListingTerm_FHA",
"Is_ListingTerm_VA_Loan",
"Is_ListingTerm_Conventional",

"Is_Ownership_Is_Private_Owned",
"Is_Ownership_Is_Corprate_Owned",
"Is_Ownership_Is_Broker_Agent_Owned",

"_Parking_Features_Garage_Door_Opener",
"Parking_Features_Garage_Faces_Front",
"Is_Garage_Detached",

"Is_Patio_Covered",
"Is_Patio_Deck",

"Is_Roof_Composition",
"Is_Roof_Aphalt",
"Is_Roof_Metal",
"Is_Roof_Shingle",

"Is_Sewer_Public",
"Is_Sewer_Septic_Tank",

"Is_Road_Paved",
"Is_Road_Unimproved",

"Does_Security_Include_Security_System",
"Does_Security_Include_Smoke_Detector",
"Does_Security_Include_Carbon_Monoxide_Detector",
"Full_Property_Address",
"MainOfficeMlsId",
"MemberMlsId"
)
Select 
"ListingId"::varchar,
"MajorChangeType" ::varchar(50),
ROUND(NULLIF("LotSizeAcres"::numeric, 0.0) * 43560,2) AS "Lot_Size_In_SqFeet",
ROUND(NULLIF("LotSizeSquareFeet"::numeric(10,0), 0.0) / 43560,2) AS "Lot_Size_In_Acres",
case when "Basement" ~* 'Full' then true else false end as "Is_Basement_Full",
case when "Basement" ~* 'Walk-Out Access' then true else false end as "Is_Basement_WalkOutAccess",
case when "Basement" ~* 'Slab' then true else false end as "Is_Basement_CrawlSpace",
case when "Basement" ~* 'Crawl Space' then true else false end as "Is_Basement_Slab",
case when "Basement" ~* 'Partial' then true else false end as "Is_Basement_Partial",

case when "Cooling" ~* 'Central Air' then true else false end as "Is_Cooling_CentralAir",
case when "Cooling" ~* 'Window Unit(s)' then true else false end as "Is_Cooling_WindowUnit"
,
case when "Fencing" ~* 'Fenced Back' then true else false end as "Is_Fencing_Back",
case when "Fencing" ~* 'Chain Link' then true else false end as "Is_Fencing_ChainLink",
case when "Fencing" ~* 'Other' then true else false end as "Is_Other_Fencing",

case when "FireplaceFeatures" ~* 'Living Room' then true else false end as "Is_Fireplace_In_LivingRoom",
case when "FireplaceFeatures" ~* 'Gas Log' then true else false end as "Is_Fireplace_GasLog",
case when "FireplaceFeatures" ~* 'Family Room' then true else false end as "Is_Fireplace_In_FamilyRoom",

case when "Flooring" ~* 'Laminate' then true else false end as "Is_Flooring_Laminate",
case when "Flooring" ~* 'Ceramic Tile' then true else false end as "Is_Flooring_Ceramic_Tile",
case when "Flooring" ~* 'Wood' then true else false end as "Is_Flooring_Wood",
case when "Flooring" ~* 'Carpet' then true else false end as "Is_Flooring_Carpet",
case when "Flooring" ~* 'Vinyl' then true else false end as "Is_Flooring_Vinyl",

case when "Heating" ~* 'Forced Air' then true else false end as "Is_Heating_ForcedAir",
case when "Heating" ~* 'Radiant' then true else false end as "Is_Heating_Radiant",
case when "Heating" ~* 'BaseBoard' then true else false end as "Is_Heating_BaseBoard",
case when "Heating" ~* 'Hot Water' then true else false end as "Is_Heating_Through_HotWater",


case when "ListingTerms" ~* 'Cash' then true else false end as "Is_ListingTerm_Cash",
case when "ListingTerms" ~* 'FHA' then true else false end as "Is_ListingTerm_FHA",
case when "ListingTerms" ~* 'VA Loan' then true else false end as "Is_ListingTerm_VA_Loan",
case when "ListingTerms" ~* 'Conventional' then true else false end as "Is_ListingTerm_Conventional",


case when "Ownership" ~* 'Private Owned' then true else false end as "Is_Ownership_Is_Private_Owned",
case when "Ownership" ~* 'Corporate Owned' then true else false end as "Is_Ownership_Is_Corporate_Owned",
case when "Ownership" ~* 'Broker/Agent Owned' then true else false end as "Is_Ownership_Is_Broker_Agent_Owned",


case when "ParkingFeatures" ~* 'Garage Door Opener' then true else false end as "Parking_Features_Garage_Door_Opener",
case when "ParkingFeatures" ~* 'Garage Faces Front' then true else false end as "Parking_Features_Garage_Faces_Front",
case when "ParkingFeatures" ~* 'Detached' then true else false end as "Is_Garage_Detached",

case when "PatioAndPorchFeatures" ~* 'Covered' then true else false end as "Is_Patio_Covered",
case when "PatioAndPorchFeatures" ~* 'Deck' then true else false end as "Is_Patio_Deck",

case when "Roof" ~* 'Composition' then true else false end as "Is_Roof_Composition",
case when "Roof" ~* 'Asphalt' then true else false end as "Is_Roof_Aphalt",
case when "Roof" ~* 'Metal' then true else false end as "Is_Roof_Metal",
case when "Roof" ~* 'Shingle' then true else false end as "Is_Roof_Shingle",

case when "Sewer" ~* 'Public' then true else false end as "Is_Sewer_Public",
case when "Sewer" ~* 'Septic Tank' then true else false end as "Is_Sewer_Septic_Tank",

case when "RoadSurfaceType" ~* 'Paved' then true else false end as "Is_Road_Paved",
case when "RoadSurfaceType" ~* 'Unimproved' then true else false end as "Is_Road_Unimproved",

case when "SecurityFeatures" ~* 'Security System' then true else false end as "Does_Security_Include_Security_System",
case when "SecurityFeatures" ~* 'Smoke Detector(s)' then true else false end as "Does_Security_Include_Smoke_Detector",
case when "SecurityFeatures" ~* 'Carbon Monoxide Detector(s)' then true else false end as "Does_Security_Include_CarbonMonoxide_Detector",

CONCAT("StreetNumber",' ',Upper(Left("StreetName",1)) || lower(substring("StreetName" from 2)),' ',"StreetSuffix",' ',"City",', ',"CountyOrParish",', ',"StateOrProvince")::varchar(50) as "Full_Property_Address", 
po."Main_Office_MlsId" AS "MainOfficeMlsId",
pm."Member_Mls_Id" AS "MemberMlsId"
FROM public.property as pp

left JOIN bronze_layer.silveroffice as po
ON pp."ListOfficeMlsId"::varchar = po."Main_Office_MlsId"

left JOIN bronze_layer.silvermembers as pm
ON pp."ListAgentMlsId"::varchar = pm."Member_Mls_Id"
on conflict("ListingId") do nothing;
