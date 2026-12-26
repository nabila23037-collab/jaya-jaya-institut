"""Readable names for the coded categories (source: UCI dataset 697 codebook)."""


def _codes(text):
    return {int(k): v for k, v in (item.split("=", 1) for item in text.split("|"))}


YES_NO = {0: "No", 1: "Yes"}

_QUALIFICATION = _codes(
    "1=Secondary education (12th year)|2=Higher ed. - bachelor's|3=Higher ed. - degree|4=Higher ed. - master's|"
    "5=Higher ed. - doctorate|6=Frequency of higher ed.|9=12th year not completed|10=11th year not completed|"
    "11=7th year (old)|12=Other - 11th year|13=2nd year complementary high school|14=10th year|15=10th year not completed|"
    "18=General commerce course|19=Basic ed. 3rd cycle (9th-11th year)|20=Complementary high school|"
    "22=Technical-professional course|25=Complementary high school not concluded|26=7th year|27=General high school 2nd cycle|"
    "29=9th year not completed|30=8th year|31=Administration and commerce course|33=Accounting and administration|34=Unknown|"
    "35=Cannot read or write|36=Can read, no 4th year|37=Basic ed. 1st cycle (4th/5th year)|38=Basic ed. 2nd cycle (6th-8th year)|"
    "39=Technological specialization|40=Higher ed. - degree (1st cycle)|41=Specialized higher studies|"
    "42=Professional higher technical course|43=Higher ed. - master (2nd cycle)|44=Higher ed. - doctorate (3rd cycle)"
)

_OCCUPATION = _codes(
    "0=Student|1=Executives and directors|2=Intellectual and scientific specialists|3=Intermediate technicians|"
    "4=Administrative staff|5=Services, security and sales|6=Skilled agriculture, fisheries, forestry|"
    "7=Skilled industry and construction|8=Machine operators and assembly|9=Unskilled workers|10=Armed forces|"
    "90=Other situation|99=Blank|101=Armed forces officers|102=Armed forces sergeants|103=Other armed forces|"
    "112=Administrative and commercial directors|114=Hotel, catering and trade directors|121=Science and engineering specialists|"
    "122=Health professionals|123=Teachers|124=Finance and administration specialists|125=ICT specialists|"
    "131=Science and engineering technicians|132=Health technicians|134=Legal, social and cultural technicians|135=ICT technicians|"
    "141=Office workers and secretaries|143=Accounting and finance operators|144=Other administrative support|"
    "151=Personal service workers|152=Sellers|153=Personal care workers|154=Protection and security|161=Market-oriented farmers|"
    "163=Subsistence farmers and fishers|171=Construction workers|172=Metalworkers|173=Printing, precision and artisans|"
    "174=Electrical and electronics workers|175=Food, wood and clothing workers|181=Plant and machine operators|"
    "182=Assembly workers|183=Drivers and mobile equipment operators|191=Cleaning workers|192=Unskilled agriculture workers|"
    "193=Unskilled industry and transport workers|194=Meal preparation assistants|195=Street vendors and services"
)

CATEGORY_LABELS = {
    "Marital_status": _codes("1=Single|2=Married|3=Widowed|4=Divorced|5=De facto union|6=Legally separated"),
    "Application_mode": _codes(
        "1=1st phase - general|2=Ordinance 612/93|5=1st phase - Azores|7=Holder of other higher course|10=Ordinance 854-B/99|"
        "15=International (bachelor)|16=1st phase - Madeira|17=2nd phase - general|18=3rd phase - general|"
        "26=Ordinance 533-A/99 b2|27=Ordinance 533-A/99 b3|39=Over 23 years old|42=Transfer|43=Change of course|"
        "44=Technological specialization diploma|51=Change of institution/course|53=Short cycle diploma|57=Change (international)"
    ),
    "Course": _codes(
        "33=Biofuel Production Technologies|171=Animation and Multimedia Design|8014=Social Service (evening)|9003=Agronomy|"
        "9070=Communication Design|9085=Veterinary Nursing|9119=Informatics Engineering|9130=Equinculture|9147=Management|"
        "9238=Social Service|9254=Tourism|9500=Nursing|9556=Oral Hygiene|9670=Advertising and Marketing Management|"
        "9773=Journalism and Communication|9853=Basic Education|9991=Management (evening)"
    ),
    "Daytime_evening_attendance": {1: "Daytime", 0: "Evening"},
    "Previous_qualification": _QUALIFICATION,
    "Nacionality": _codes(
        "1=Portuguese|2=German|6=Spanish|11=Italian|13=Dutch|14=English|17=Lithuanian|21=Angolan|22=Cape Verdean|24=Guinean|"
        "25=Mozambican|26=Santomean|32=Turkish|41=Brazilian|62=Romanian|100=Moldovan|101=Mexican|103=Ukrainian|105=Russian|"
        "108=Cuban|109=Colombian"
    ),
    "Mothers_qualification": _QUALIFICATION,
    "Fathers_qualification": _QUALIFICATION,
    "Mothers_occupation": _OCCUPATION,
    "Fathers_occupation": _OCCUPATION,
    "Displaced": YES_NO,
    "Educational_special_needs": YES_NO,
    "Debtor": YES_NO,
    "Tuition_fees_up_to_date": YES_NO,
    "Gender": {0: "Female", 1: "Male"},
    "Scholarship_holder": YES_NO,
    "International": YES_NO,
}
