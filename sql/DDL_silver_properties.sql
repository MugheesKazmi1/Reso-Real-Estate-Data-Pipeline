create table bronze_layer.SilverProperty(
"ListingId" varchar primary key ,
"MajorChangeType" varchar(50),
"Lot_Size_In_SqFeet" numeric,
"Lot_Size_In_Acres" numeric,

"Is_Basement_Full" boolean,
"Is_Basement_WalkOutAccess" boolean,
"Is_Basement_CrawlSpace" boolean,
"Is_Basement_Slab" boolean,
"Is_Basement_Partial" boolean,

"Is_Cooling_CentralAir" boolean,
"Is_Cooling_WindowUnit" boolean,

"Is_Fencing_Back" boolean,
"IsFencingChainLink" boolean,
"Is_Other_Fencing" boolean,

"Is_Fireplace_In_LivingRoom" boolean,
"Is_Fireplace_GasLog" boolean,
"Is_Fireplace_In_FamilyRoom" boolean,

"Is_Flooring_Laminate" boolean,
"Is_Flooring_Ceramic_Tile" boolean,
"Is_Flooring_Wood" boolean,
"Is_Flooring_Carpet" boolean,
"Is_Flooring_Vinyl" boolean,

"Is_Heating_ForcedAir" boolean,
"Is_Heating_Radiant" boolean,
"Is_Heating_BaseBoard" boolean,
"Is_Heating_Through_HotWater" boolean,

"Is_ListingTerm_Cash" boolean,
"Is_ListingTerm_FHA" boolean,
"Is_ListingTerm_VA_Loan" boolean,
"Is_ListingTerm_Conventional" boolean,

"Is_Ownership_Is_Private_Owned" boolean,
"Is_Ownership_Is_Corprate_Owned" boolean,
"Is_Ownership_Is_Broker_Agent_Owned" boolean,

"_Parking_Features_Garage_Door_Opener" boolean,
"Parking_Features_Garage_Faces_Front" boolean,
"Is_Garage_Detached" boolean,

"Is_Patio_Covered" boolean,
"Is_Patio_Deck" boolean,

"Is_Roof_Composition" boolean,
"Is_Roof_Aphalt"boolean,
"Is_Roof_Metal"boolean,
"Is_Roof_Shingle" boolean,

"Is_Sewer_Public" boolean,
"Is_Sewer_Septic_Tank" boolean,

"Is_Road_Paved" boolean,
"Is_Road_Unimproved" boolean,

"Does_Security_Include_Security_System" boolean,
"Does_Security_Include_Smoke_Detector" boolean,
"Does_Security_Include_Carbon_Monoxide_Detector" boolean,
"Full_Property_Address" varchar,
"MainOfficeMlsId" varchar(50) references bronze_layer.silverOffice("Main_Office_MlsId"),
"MemberMlsId" varchar(50) references bronze_layer.silverMembers("Member_Mls_Id")
);
