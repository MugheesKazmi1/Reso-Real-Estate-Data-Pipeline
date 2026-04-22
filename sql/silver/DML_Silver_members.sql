insert into bronze_layer.silvermembers(
"Member_Mls_Id",
"Member_Full_Name",
"Member_Nick_name",
"Member_Preferred_Phone",
"Member_Office_Phone",
"Member_Mobile_Phone",
"Member_Email",
"Member_Address1",
"Member_Address2",
"Member_City",
"Member_Fax",
"Member_Postal_Code",
"MemberStateLicense"
)
select
"MemberMlsId" ::varchar(50),
"MemberFullName" :: varchar(50),
"MemberNickname" :: varchar(50),
"MemberPreferredPhone" :: varchar(50),
"MemberOfficePhone" :: varchar(50),
"MemberMobilePhone" :: varchar(50),
"MemberEmail" :: varchar(50),
"MemberAddress1" :: varchar(50),
"MemberAddress2" :: varchar(50),
"MemberCity" :: varchar(20),
"MemberFax" :: varchar(50),
"MemberPostalCode" :: varchar(50),
"MemberStateLicense" :: varchar(50)
from public.members
on conflict("Member_Mls_Id") do nothing;
