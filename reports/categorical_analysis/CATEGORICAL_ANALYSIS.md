# Phase 3: Comprehensive Categorical Data Analysis Report

Generated: 2026-11-28 23:24:19
Total categorical columns analyzed: 190

*Note: Analysis based on FULL dataset (all 168 files processed locally).*

## Summary
- **Total categorical columns**: 190
- **High cardinality (>100)**: 75
- **Columns with invalid values (per OPM)**: 55
- **Columns with rare categories (<0.1%)**: 154

### Employment (61 columns)

#### duty_station_code
- **Cardinality**: 20661 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 8.14%
- **Rare categories (<0.1%)**: 20551 (23.28% of records)
- **Top values**:
  - NULL: 56,960,035 (46.28%)
  - 110010001: 6,570,901 (5.34%)
  - 426540101: 789,225 (0.64%)
  - 483280201: 755,737 (0.61%)
  - 240130031: 734,509 (0.60%)

#### duty_station_city
- **Cardinality**: 13063 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 8.18%
- **Rare categories (<0.1%)**: 12947 (21.37% of records)
- **Top values**:
  - NULL: 57,255,503 (46.52%)
  - WASHINGTON: 6,579,350 (5.35%)
  - ATLANTA: 1,114,439 (0.91%)
  - PHILADELPHIA: 790,686 (0.64%)
  - HOUSTON: 770,688 (0.63%)

#### core_based_statistical_area
- **Cardinality**: 1852 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 12.02%
- **Rare categories (<0.1%)**: 1747 (15.25% of records)
- **Top values**:
  - NULL: 59,810,974 (48.60%)
  - WASHINGTON-ARLINGTON-ALEXANDRIA, DC-VA-MD-WV METROPOLITAN STATISTICAL AREA: 11,909,624 (9.68%)
  - ATLANTA-SANDY SPRINGS-ROSWELL, GA: 1,268,768 (1.03%)
  - NEW YORK-NEWARK-JERSEY CITY, NY-NJ: 1,227,375 (1.00%)
  - CHICAGO-NAPERVILLE-ELGIN, IL-IN: 914,982 (0.74%)

#### duty_station_county
- **Cardinality**: 1823 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 9.93%
- **Rare categories (<0.1%)**: 1704 (13.79% of records)
- **Top values**:
  - NULL: 57,824,195 (46.98%)
  - DISTRICT OF COLUMBIA: 6,639,167 (5.39%)
  - MONTGOMERY: 2,684,394 (2.18%)
  - PRINCE GEORGE'S: 1,191,724 (0.97%)
  - JEFFERSON: 1,110,173 (0.90%)

#### core_based_statistical_area_code
- **Cardinality**: 1009 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 12.01%
- **Rare categories (<0.1%)**: 914 (10.17% of records)
- **Top values**:
  - NULL: 59,776,968 (48.57%)
  - 47900: 11,909,451 (9.68%)
  - 12060: 1,859,408 (1.51%)
  - 35620: 1,815,527 (1.48%)
  - 16980: 1,337,365 (1.09%)

#### personnel_office_identifier_code
- **Cardinality**: 862 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 9.05%
- **Rare categories (<0.1%)**: 699 (15.12% of records)
- **Top values**:
  - NULL: 57,711,794 (46.89%)
  - 2753: 1,188,246 (0.97%)
  - 1816: 1,086,570 (0.88%)
  - 1189: 1,066,699 (0.87%)
  - 1166: 932,133 (0.76%)

#### occupational_series_code
- **Cardinality**: 678 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 527 (10.81% of records)
- **Top values**:
  - 0610: 5,910,924 (4.80%)
  - 0301: 5,869,012 (4.77%)
  - 2210: 5,286,729 (4.30%)
  - 0343: 4,978,913 (4.05%)
  - 1802: 3,119,830 (2.53%)

#### occupational_series
- **Cardinality**: 677 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 526 (10.81% of records)
- **Top values**:
  - NURSE: 5,910,924 (4.80%)
  - MISCELLANEOUS ADMINISTRATION AND PROGRAM: 5,869,012 (4.77%)
  - INFORMATION TECHNOLOGY MANAGEMENT: 5,286,729 (4.30%)
  - MANAGEMENT AND PROGRAM ANALYSIS: 4,978,913 (4.05%)
  - COMPLIANCE INSPECTION AND SUPPORT: 3,119,830 (2.53%)

#### bargaining_unit_code
- **Cardinality**: 657 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 9.07%
- **Rare categories (<0.1%)**: 617 (4.91% of records)
- **Top values**:
  - NULL: 57,769,880 (46.94%)
  - 8888: 21,057,668 (17.11%)
  - 1272: 8,403,918 (6.83%)
  - 7777: 8,049,286 (6.54%)
  - 1276: 5,871,425 (4.77%)

#### bargaining_unit
- **Cardinality**: 640 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 9.07%
- **Rare categories (<0.1%)**: 603 (4.33% of records)
- **Top values**:
  - NULL: 57,753,097 (46.92%)
  - UNKNOWN: 21,057,668 (17.11%)
  - DEPARTMENT OF VETERAN AFFAIRS, WASHINGTON, D.C.: 8,097,250 (6.58%)
  - ELIGIBLE BUT NOT IN A BARGAINING UNIT: 8,049,286 (6.54%)
  - VETERANS AFFAIRS; WASHINGTON, DC: 6,400,124 (5.20%)

#### agency_subelement_code
- **Cardinality**: 575 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 441 (8.01% of records)
- **Top values**:
  - VATA: 22,903,661 (18.61%)
  - TR93: 4,915,599 (3.99%)
  - AF1M: 3,860,037 (3.14%)
  - HSBD: 3,678,851 (2.99%)
  - HSBC: 3,518,968 (2.86%)

#### agency_subelement
- **Cardinality**: 556 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 419 (7.72% of records)
- **Top values**:
  - VETERANS HEALTH ADMINISTRATION: 22,903,661 (18.61%)
  - INTERNAL REVENUE SERVICE: 4,915,599 (3.99%)
  - AIR FORCE MATERIEL COMMAND: 3,860,037 (3.14%)
  - CUSTOMS AND BORDER PROTECTION: 3,678,851 (2.99%)
  - TRANSPORTATION SECURITY ADMINISTRATION: 3,518,968 (2.86%)

#### consolidated_statistical_area
- **Cardinality**: 358 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 13.78%
- **Rare categories (<0.1%)**: 262 (6.36% of records)
- **Top values**:
  - NULL: 64,450,941 (52.37%)
  - WASHINGTON-BALTIMORE-ARLINGTON, DC-MD-VA-WV-PA: 9,285,046 (7.54%)
  - NO DATA REPORTED: 5,000,534 (4.06%)
  - WASHINGTON-BALTIMORE-ARLINGTON, DC-MD-VA-WV-PA COMBINED STATISTICAL AREA: 4,261,771 (3.46%)
  - ATLANTA-ATHENS-CLARKE COUNTY-SANDY SPRINGS, GA-AL: 1,317,365 (1.07%)

#### duty_station_county_code
- **Cardinality**: 328 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 9.93%
- **Rare categories (<0.1%)**: 241 (2.64% of records)
- **Top values**:
  - NULL: 57,824,016 (46.98%)
  - 001: 8,509,092 (6.91%)
  - 031: 4,230,325 (3.44%)
  - 033: 2,070,893 (1.68%)
  - 003: 1,737,818 (1.41%)

#### grade
- **Cardinality**: 231 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 200 (1.46% of records)
- **Top values**:
  - 12: 17,824,249 (14.48%)
  - 13: 15,958,543 (12.97%)
  - 11: 12,256,407 (9.96%)
  - 09: 8,702,133 (7.07%)
  - 14: 8,676,671 (7.05%)

#### duty_station_state_country_territory_code
- **Cardinality**: 228 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 8.14%
- **Rare categories (<0.1%)**: 175 (0.15% of records)
- **Top values**:
  - NULL: 56,960,035 (46.28%)
  - 11: 6,639,167 (5.39%)
  - 24: 5,126,166 (4.17%)
  - 06: 4,710,467 (3.83%)
  - 48: 4,404,372 (3.58%)

#### consolidated_statistical_area_code
- **Cardinality**: 208 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 16.07%
- **Rare categories (<0.1%)**: 133 (3.15% of records)
- **Top values**:
  - NULL: 69,502,593 (56.47%)
  - 548: 13,546,631 (11.01%)
  - 408: 2,035,173 (1.65%)
  - 122: 1,930,522 (1.57%)
  - 348: 1,516,305 (1.23%)

#### pay_plan_code
- **Cardinality**: 182 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 145 (2.74% of records)
- **Top values**:
  - GS: 81,065,488 (65.86%)
  - WG: 6,949,870 (5.65%)
  - VN: 4,870,795 (3.96%)
  - SV: 3,510,848 (2.85%)
  - NH: 3,320,999 (2.70%)

#### pay_plan
- **Cardinality**: 181 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 142 (2.59% of records)
- **Top values**:
  - GENERAL SCHEDULE: 81,065,488 (65.86%)
  - NONSUPERVISORY PAY SCHEDULES - FEDERAL WAGE SYSTEM: 6,949,870 (5.65%)
  - NURSING: 4,870,795 (3.96%)
  - TRANSPORTATION SECURITY ADMINISTRATION EMPLOYEES OTHER THAN EXECUTIVES: 3,510,848 (2.85%)
  - BUSINESS MANAGEMENT AND TECHNICAL MANAGEMENT PROFESSIONAL: 3,320,999 (2.70%)

#### duty_station_country
- **Cardinality**: 172 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 8.14%
- **Rare categories (<0.1%)**: 170 (0.11% of records)
- **Top values**:
  - UNITED STATES: 65,982,373 (53.61%)
  - NULL: 56,960,035 (46.28%)
  - GERMANY: 5,336 (0.00%)
  - SOUTH AFRICA: 4,787 (0.00%)
  - THAILAND: 3,825 (0.00%)

#### duty_station_country_code
- **Cardinality**: 172 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 8.14%
- **Rare categories (<0.1%)**: 170 (0.11% of records)
- **Top values**:
  - US: 65,982,198 (53.61%)
  - NULL: 56,960,210 (46.28%)
  - GM: 5,336 (0.00%)
  - SF: 4,787 (0.00%)
  - TH: 3,825 (0.00%)

#### agency
- **Cardinality**: 136 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 106 (1.25% of records)
- **Top values**:
  - DEPARTMENT OF VETERANS AFFAIRS: 25,679,701 (20.86%)
  - DEPARTMENT OF HOMELAND SECURITY: 12,450,744 (10.12%)
  - DEPARTMENT OF THE ARMY: 12,159,427 (9.88%)
  - DEPARTMENT OF THE NAVY: 11,990,999 (9.74%)
  - DEPARTMENT OF THE AIR FORCE: 9,273,245 (7.53%)

#### agency_code
- **Cardinality**: 134 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 104 (1.25% of records)
- **Top values**:
  - VA: 25,679,701 (20.86%)
  - HS: 12,450,744 (10.12%)
  - AR: 12,159,427 (9.88%)
  - NV: 11,990,999 (9.74%)
  - AF: 9,273,245 (7.53%)

#### department
- **Cardinality**: 133 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 106 (1.25% of records)
- **Top values**:
  - DEPARTMENT OF DEFENSE: 41,655,903 (33.84%)
  - DEPARTMENT OF VETERANS AFFAIRS: 25,679,701 (20.86%)
  - DEPARTMENT OF HOMELAND SECURITY: 12,450,744 (10.12%)
  - DEPARTMENT OF JUSTICE: 6,395,466 (5.20%)
  - DEPARTMENT OF THE TREASURY: 5,703,138 (4.63%)

#### department_code
- **Cardinality**: 132 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 105 (1.25% of records)
- **Top values**:
  - DOD: 41,655,903 (33.84%)
  - VA: 25,679,701 (20.86%)
  - HS: 12,450,744 (10.12%)
  - DJ: 6,395,466 (5.20%)
  - TR: 5,703,138 (4.63%)

#### step_or_rate_type
- **Cardinality**: 117 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 100 (0.51% of records)
- **Top values**:
  - RATE 00: 19,460,832 (15.81%)
  - RATE 01: 15,231,188 (12.38%)
  - RATE 05: 12,580,144 (10.22%)
  - RATE 04: 12,399,940 (10.07%)
  - RATE 10: 11,962,942 (9.72%)

#### step_or_rate_type_code
- **Cardinality**: 116 (HIGH)
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 100 (0.51% of records)
- **Top values**:
  - 00: 19,460,832 (15.81%)
  - 01: 15,231,188 (12.38%)
  - 05: 12,580,144 (10.22%)
  - 04: 12,399,940 (10.07%)
  - 10: 11,962,942 (9.72%)

#### locality_pay_area
- **Cardinality**: 72 
- **Total records**: 123,078,484
- **Null %**: 8.14%
- **Rare categories (<0.1%)**: 15 (0.81% of records)
- **Top values**:
  - NULL: 56,960,035 (46.28%)
  - REST OF THE UNITED STATES AND ITS TERRITORIES AND POSSESSIONS: 20,080,222 (16.32%)
  - WASHINGTON-BALTIMORE-ARLINGTON, DC-MD-VA-WV-PA: 13,608,711 (11.06%)
  - NEW YORK-NEWARK, NY-NJ-CT-PA: 2,181,561 (1.77%)
  - ATLANTA-ATHENS-CLARKE COUNTY-SANDY SPRINGS, GA-AL: 1,960,451 (1.59%)

#### locality_pay_area_code
- **Cardinality**: 60 
- **Total records**: 123,078,484
- **Null %**: 8.14%
- **Rare categories (<0.1%)**: 7 (0.36% of records)
- **Top values**:
  - NULL: 56,960,035 (46.28%)
  - ZX: 20,080,222 (16.32%)
  - WA: 13,608,711 (11.06%)
  - NY: 2,181,561 (1.77%)
  - AT: 1,960,451 (1.59%)

#### occupational_group
- **Cardinality**: 60 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 19 (0.94% of records)
- **Top values**:
  - MEDICAL, HOSPITAL, DENTAL, AND PUBLIC HEALTH GROUP: 19,463,790 (15.81%)
  - GENERAL ADMINISTRATIVE, CLERICAL, AND OFFICE SERVICES GROUP: 18,033,231 (14.65%)
  - INVESTIGATION GROUP: 11,601,398 (9.43%)
  - ENGINEERING AND ARCHITECTURE GROUP: 7,707,822 (6.26%)
  - LEGAL AND KINDRED GROUP: 7,053,405 (5.73%)

#### occupational_group_code
- **Cardinality**: 60 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 19 (0.94% of records)
- **Top values**:
  - 06: 19,463,790 (15.81%)
  - 03: 18,033,231 (14.65%)
  - 18: 11,601,398 (9.43%)
  - 08: 7,707,822 (6.26%)
  - 09: 7,053,405 (5.73%)

#### snapshot_yyyymm
- **Cardinality**: 56 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - 202410: 2,313,562 (1.88%)
  - 202409: 2,313,216 (1.88%)
  - 202412: 2,312,301 (1.88%)
  - 202411: 2,311,322 (1.88%)
  - 202408: 2,310,761 (1.88%)

#### source_file
- **Cardinality**: 56 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - employment_202410_4: 2,313,562 (1.88%)
  - employment_202409_4: 2,313,216 (1.88%)
  - employment_202412_4: 2,312,301 (1.88%)
  - employment_202411_4: 2,311,322 (1.88%)
  - employment_202408_4: 2,310,761 (1.88%)

#### duty_station_state
- **Cardinality**: 53 
- **Total records**: 123,078,484
- **Null %**: 8.14%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - NULL: 56,960,035 (46.28%)
  - DISTRICT OF COLUMBIA: 6,639,167 (5.39%)
  - MARYLAND: 5,126,166 (4.17%)
  - CALIFORNIA: 4,710,467 (3.83%)
  - TEXAS: 4,404,372 (3.58%)

#### duty_station_state_abbreviation
- **Cardinality**: 53 
- **Total records**: 123,078,484
- **Null %**: 8.14%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - NULL: 56,960,035 (46.28%)
  - DC: 6,639,167 (5.39%)
  - MD: 5,126,166 (4.17%)
  - CA: 4,710,467 (3.83%)
  - TX: 4,404,372 (3.58%)

#### education_level
- **Cardinality**: 24 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 4 (0.19% of records)
- **Top values**:
  - HIGH SCHOOL GRADUATE OR CERTIFICATE OF EQUIVALENCY: 33,039,247 (26.84%)
  - BACHELOR'S DEGREE: 32,735,601 (26.60%)
  - MASTER'S DEGREE: 21,066,912 (17.12%)
  - ASSOCIATE DEGREE: 7,714,129 (6.27%)
  - DOCTORATE DEGREE: 4,678,324 (3.80%)

#### education_level_code
- **Cardinality**: 23 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 3 (0.10% of records)
- **Top values**:
  - 04: 33,039,247 (26.84%)
  - 13: 32,735,601 (26.60%)
  - 17: 21,066,912 (17.12%)
  - 10: 7,714,129 (6.27%)
  - 21: 4,678,324 (3.80%)

#### appointment_type
- **Cardinality**: 21 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 10 (0.25% of records)
- **Top values**:
  - CAREER (COMPETITIVE SERVICE PERMANENT): 66,238,718 (53.82%)
  - OTHER (EXCEPTED SERVICE PERMANENT): 29,358,929 (23.85%)
  - CAREER-CONDITIONAL (COMPETITIVE SERVICE PERMANENT): 15,122,065 (12.29%)
  - SCHEDULE A (EXCEPTED SERVICE PERMANENT): 3,700,287 (3.01%)
  - OTHER (EXCEPTED SERVICE NONPERMANENT): 3,647,778 (2.96%)

#### appointment_type_code
- **Cardinality**: 21 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 10 (0.25% of records)
- **Top values**:
  - 10: 66,238,718 (53.82%)
  - 38: 29,358,929 (23.85%)
  - 15: 15,122,065 (12.29%)
  - 30: 3,700,287 (3.01%)
  - 48: 3,647,778 (2.96%)

#### age_bracket
- **Cardinality**: 12 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.00% of records)
- **INVALID VALUES (per OPM)**: 12 - 40-44, 50-54, 45-49, 55-59, 35-39, 60-64, 30-34, 25-29, 65 OR MORE, 20-24
- **OPM Domain**: Validated against official values
- **Top values**:
  - 40-44: 17,918,633 (14.56%)
  - 50-54: 16,742,654 (13.60%)
  - 45-49: 16,628,518 (13.51%)
  - 55-59: 16,252,605 (13.21%)
  - 35-39: 15,404,800 (12.52%)

#### work_schedule
- **Cardinality**: 12 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 6 (0.02% of records)
- **INVALID VALUES (per OPM)**: 11 - FULL-TIME, PART-TIME, INTERMITTENT, FULL-TIME SEASONAL, INTERMITTENT SEASONAL, PART-TIME SEASONAL, PART-TIME JOB SHARER, PHASED EMPLOYMENT/PHASED RETIREMENT, BAYLOR PLAN, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - FULL-TIME: 116,842,028 (94.93%)
  - PART-TIME: 2,373,379 (1.93%)
  - INTERMITTENT: 2,052,458 (1.67%)
  - FULL-TIME SEASONAL: 1,462,823 (1.19%)
  - INTERMITTENT SEASONAL: 193,737 (0.16%)

#### work_schedule_code
- **Cardinality**: 11 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 5 (0.02% of records)
- **INVALID VALUES (per OPM)**: 6 - G, J, Q, R, B, T
- **OPM Domain**: Validated against official values
- **Top values**:
  - F: 116,842,028 (94.93%)
  - P: 2,373,379 (1.93%)
  - I: 2,052,458 (1.67%)
  - G: 1,462,823 (1.19%)
  - J: 193,737 (0.16%)

#### pay_basis
- **Cardinality**: 9 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 4 (0.05% of records)
- **INVALID VALUES (per OPM)**: 8 - PER ANNUM, PER HOUR, SCHOOL YEAR, PER DIEM, WITHOUT COMPENSATION, PIECE WORK, FEE BASIS, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - PER ANNUM: 111,740,452 (90.79%)
  - PER HOUR: 10,532,485 (8.56%)
  - SCHOOL YEAR: 337,886 (0.27%)
  - NULL: 210,939 (0.17%)
  - PER DIEM: 199,496 (0.16%)

#### occupational_category
- **Cardinality**: 8 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 2 (0.07% of records)
- **INVALID VALUES (per OPM)**: 7 - ADMINISTRATIVE, PROFESSIONAL, TECHNICAL, BLUE COLLAR, CLERICAL, OTHER WHITE COLLAR, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - ADMINISTRATIVE: 48,153,661 (39.12%)
  - PROFESSIONAL: 34,890,894 (28.35%)
  - TECHNICAL: 16,389,150 (13.32%)
  - BLUE COLLAR: 9,949,617 (8.08%)
  - CLERICAL: 9,019,364 (7.33%)

#### pay_basis_code
- **Cardinality**: 8 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 3 (0.05% of records)
- **INVALID VALUES (per OPM)**: 3 - SY, WC, FB
- **OPM Domain**: Validated against official values
- **Top values**:
  - PA: 111,740,452 (90.79%)
  - PH: 10,532,485 (8.56%)
  - SY: 337,886 (0.27%)
  - NULL: 210,945 (0.17%)
  - PD: 199,496 (0.16%)

#### occupational_category_code
- **Cardinality**: 7 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.07% of records)
- **INVALID VALUES (per OPM)**: 1 - B
- **OPM Domain**: Validated against official values
- **Top values**:
  - A: 48,153,661 (39.12%)
  - P: 34,890,894 (28.35%)
  - T: 16,389,150 (13.32%)
  - B: 9,949,617 (8.08%)
  - C: 9,019,364 (7.33%)

#### stem_occupation_type
- **Cardinality**: 7 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.06% of records)
- **INVALID VALUES (per OPM)**: 7 - ALL OTHER OCCUPATIONS, HEALTH OCCUPATIONS, SCIENCE OCCUPATIONS, ENGINEERING OCCUPATIONS, TECHNOLOGY OCCUPATIONS, MATHEMATICS OCCUPATIONS, UNSPECIFIED
- **OPM Domain**: Validated against official values
- **Top values**:
  - ALL OTHER OCCUPATIONS: 90,609,365 (73.62%)
  - HEALTH OCCUPATIONS: 12,378,792 (10.06%)
  - SCIENCE OCCUPATIONS: 7,277,725 (5.91%)
  - ENGINEERING OCCUPATIONS: 6,134,191 (4.98%)
  - TECHNOLOGY OCCUPATIONS: 5,286,729 (4.30%)

#### supervisory_status
- **Cardinality**: 7 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.00% of records)
- **INVALID VALUES (per OPM)**: 6 - ALL OTHER POSITIONS, SUPERVISOR OR MANAGER, SUPERVISOR (CSRA), LEADER, TEAM LEADER, MANAGEMENT OFFICIAL (CSRA)
- **OPM Domain**: Validated against official values
- **Top values**:
  - ALL OTHER POSITIONS: 103,278,975 (83.91%)
  - SUPERVISOR OR MANAGER: 14,540,762 (11.81%)
  - SUPERVISOR (CSRA): 1,729,544 (1.41%)
  - LEADER: 1,719,811 (1.40%)
  - TEAM LEADER: 906,073 (0.74%)

#### supervisory_status_code
- **Cardinality**: 7 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.00% of records)
- **INVALID VALUES (per OPM)**: 3 - 8, 6, 7
- **OPM Domain**: Validated against official values
- **Top values**:
  - 8: 103,278,975 (83.91%)
  - 2: 14,540,762 (11.81%)
  - 4: 1,729,544 (1.41%)
  - 6: 1,719,811 (1.40%)
  - 7: 906,073 (0.74%)

#### education_level_bracket
- **Cardinality**: 6 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **INVALID VALUES (per OPM)**: 6 - HIGH SCHOOL OR LESS, BACHELORS DEGREE, MASTERS OR PROFESSIONAL DEGREE, SOME COLLEGE OR ASSOCIATES DEGREE, DOCTORATE DEGREE, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - HIGH SCHOOL OR LESS: 35,210,686 (28.61%)
  - BACHELORS DEGREE: 34,042,923 (27.66%)
  - MASTERS OR PROFESSIONAL DEGREE: 26,544,912 (21.57%)
  - SOME COLLEGE OR ASSOCIATES DEGREE: 21,909,797 (17.80%)
  - DOCTORATE DEGREE: 5,134,388 (4.17%)

#### position_occupied
- **Cardinality**: 6 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 2 (0.03% of records)
- **INVALID VALUES (per OPM)**: 5 - COMPETITIVE SERVICE, EXCEPTED SERVICE, SES CAREER RESERVED, SES GENERAL, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - COMPETITIVE SERVICE: 83,405,836 (67.77%)
  - EXCEPTED SERVICE: 39,181,548 (31.83%)
  - SES CAREER RESERVED: 246,720 (0.20%)
  - SES GENERAL: 207,705 (0.17%)
  - NULL: 36,612 (0.03%)

#### tenure
- **Cardinality**: 6 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 2 (0.01% of records)
- **INVALID VALUES (per OPM)**: 5 - TENURE GROUP 1 - CAREER OR SERVING AN APPOINTMENT CARRYING NO RESTRICTION OR CONDITION, TENURE GROUP 2 - CAREER-CONDITIONAL OR OTHER APPT THAT IS CONDITIONAL OR REQUIRES PROBATIONARY OR TRIAL PERIOD, TENURE GROUP 3 - TAPER/TERM OR PROVISIONAL OR APPTS W/OUT TIME LIMIT BUT NOT ACTUALLY OR POTENTIALLY PERMANENT, NO TENURE GROUP - EMPLOYEES (E.G., TEMPORARIES OR SES) NOT IN TENURE GROUPS 1, 2, OR 3 FOR RIF PURPOSES, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - TENURE GROUP 1 - CAREER OR SERVING AN APPOINTMENT CARRYING NO RESTRICTION OR CONDITION: 94,712,351 (76.95%)
  - TENURE GROUP 2 - CAREER-CONDITIONAL OR OTHER APPT THAT IS CONDITIONAL OR REQUIRES PROBATIONARY OR TRIAL PERIOD: 20,326,522 (16.52%)
  - TENURE GROUP 3 - TAPER/TERM OR PROVISIONAL OR APPTS W/OUT TIME LIMIT BUT NOT ACTUALLY OR POTENTIALLY PERMANENT: 4,519,362 (3.67%)
  - NO TENURE GROUP - EMPLOYEES (E.G., TEMPORARIES OR SES) NOT IN TENURE GROUPS 1, 2, OR 3 FOR RIF PURPOSES: 3,513,247 (2.85%)
  - NULL: 6,821 (0.01%)

#### bargaining_unit_status
- **Cardinality**: 5 
- **Total records**: 123,078,484
- **Null %**: 9.05%
- **Rare categories (<0.1%)**: 1 (0.05% of records)
- **INVALID VALUES (per OPM)**: 4 - ELIGIBLE_IN_BU, NOT_ELIGIBLE, ELIGIBLE_NOT_IN_BU, UNKNOWN
- **OPM Domain**: Validated against official values
- **Top values**:
  - NULL: 57,706,029 (46.89%)
  - ELIGIBLE_IN_BU: 36,201,650 (29.41%)
  - NOT_ELIGIBLE: 21,057,668 (17.11%)
  - ELIGIBLE_NOT_IN_BU: 8,049,286 (6.54%)
  - UNKNOWN: 63,851 (0.05%)

#### position_occupied_code
- **Cardinality**: 5 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.03% of records)
- **OPM Domain**: Validated against official values
- **Top values**:
  - 1: 83,405,836 (67.77%)
  - 2: 39,181,548 (31.83%)
  - 4: 246,720 (0.20%)
  - 3: 207,705 (0.17%)
  - NULL: 36,675 (0.03%)

#### tenure_code
- **Cardinality**: 5 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.01% of records)
- **INVALID VALUES (per OPM)**: 1 - 0
- **OPM Domain**: Validated against official values
- **Top values**:
  - 1: 94,712,351 (76.95%)
  - 2: 20,326,522 (16.52%)
  - 3: 4,519,362 (3.67%)
  - 0: 3,513,247 (2.85%)
  - NULL: 7,002 (0.01%)

#### stem_occupation
- **Cardinality**: 4 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.06% of records)
- **INVALID VALUES (per OPM)**: 4 - ALL OTHER OCCUPATIONS, STEM OCCUPATIONS, HEALTH OCCUPATIONS, UNSPECIFIED
- **OPM Domain**: Validated against official values
- **Top values**:
  - ALL OTHER OCCUPATIONS: 90,609,365 (73.62%)
  - STEM OCCUPATIONS: 20,013,185 (16.26%)
  - HEALTH OCCUPATIONS: 12,378,792 (10.06%)
  - UNSPECIFIED: 77,142 (0.06%)

#### flsa_category
- **Cardinality**: 3 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.00% of records)
- **INVALID VALUES (per OPM)**: 2 - EXEMPT EMPLOYEE, NONEXEMPT EMPLOYEE
- **OPM Domain**: Validated against official values
- **Top values**:
  - EXEMPT EMPLOYEE: 70,207,870 (57.04%)
  - NONEXEMPT EMPLOYEE: 52,869,433 (42.96%)
  - NULL: 1,181 (0.00%)

#### flsa_category_code
- **Cardinality**: 3 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.00% of records)
- **OPM Domain**: Validated against official values
- **Top values**:
  - E: 70,207,870 (57.04%)
  - N: 52,869,433 (42.96%)
  - NULL: 1,181 (0.00%)

#### cfo_act_agency_indicator
- **Cardinality**: 2 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **INVALID VALUES (per OPM)**: 2 - CFO ACT AGENCY, OTHER AGENCY
- **OPM Domain**: Validated against official values
- **Top values**:
  - CFO ACT AGENCY: 120,646,587 (98.02%)
  - OTHER AGENCY: 2,431,897 (1.98%)

#### nsftp_indicator
- **Cardinality**: 2 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **OPM Domain**: Validated against official values
- **Top values**:
  - Y: 111,748,586 (90.79%)
  - N: 11,329,898 (9.21%)

#### veteran_indicator
- **Cardinality**: 2 
- **Total records**: 123,078,484
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **OPM Domain**: Validated against official values
- **Top values**:
  - N: 88,099,009 (71.58%)
  - Y: 34,979,475 (28.42%)

### Accessions (64 columns)

#### duty_station_code
- **Cardinality**: 12608 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 27.15%
- **Rare categories (<0.1%)**: 12499 (25.52% of records)
- **Top values**:
  - NULL: 526,459 (45.09%)
  - 110010001: 66,660 (5.71%)
  - 426540101: 7,431 (0.64%)
  - 483280201: 6,268 (0.54%)
  - 471620157: 6,063 (0.52%)

#### duty_station_city
- **Cardinality**: 8735 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 27.35%
- **Rare categories (<0.1%)**: 8623 (23.89% of records)
- **Top values**:
  - NULL: 530,556 (45.44%)
  - WASHINGTON: 66,723 (5.71%)
  - ATLANTA: 7,540 (0.65%)
  - PHILADELPHIA: 7,437 (0.64%)
  - HOUSTON: 6,414 (0.55%)

#### core_based_statistical_area
- **Cardinality**: 1821 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 31.48%
- **Rare categories (<0.1%)**: 1707 (16.87% of records)
- **Top values**:
  - NULL: 572,605 (49.04%)
  - WASHINGTON-ARLINGTON-ALEXANDRIA, DC-VA-MD-WV METROPOLITAN STATISTICAL AREA: 101,378 (8.68%)
  - ATLANTA-SANDY SPRINGS-ROSWELL, GA: 8,847 (0.76%)
  - NEW YORK-NEWARK-JERSEY CITY, NY-NJ: 8,640 (0.74%)
  - NEW YORK-NEWARK-JERSEY CITY, NY-NJ-PA METROPOLITAN STATISTICAL AREA: 8,192 (0.70%)

#### duty_station_county
- **Cardinality**: 1734 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 27.61%
- **Rare categories (<0.1%)**: 1614 (16.10% of records)
- **Top values**:
  - NULL: 535,104 (45.83%)
  - DISTRICT OF COLUMBIA: 67,314 (5.77%)
  - MONTGOMERY: 18,744 (1.61%)
  - DE KALB: 10,052 (0.86%)
  - LOS ANGELES: 8,865 (0.76%)

#### core_based_statistical_area_code
- **Cardinality**: 991 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 31.45%
- **Rare categories (<0.1%)**: 892 (11.48% of records)
- **Top values**:
  - NULL: 572,104 (49.00%)
  - 47900: 101,341 (8.68%)
  - 35620: 16,915 (1.45%)
  - 12060: 15,915 (1.36%)
  - 19100: 10,925 (0.94%)

#### personnel_office_identifier_code
- **Cardinality**: 848 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 27.44%
- **Rare categories (<0.1%)**: 678 (15.79% of records)
- **Top values**:
  - NULL: 531,504 (45.52%)
  - 2753: 16,971 (1.45%)
  - 1798: 16,125 (1.38%)
  - 4299: 8,326 (0.71%)
  - 2951: 8,245 (0.71%)

#### occupational_series
- **Cardinality**: 644 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 479 (9.07% of records)
- **Top values**:
  - NURSE: 55,893 (4.79%)
  - MISCELLANEOUS CLERK AND ASSISTANT: 49,115 (4.21%)
  - MISCELLANEOUS ADMINISTRATION AND PROGRAM: 46,462 (3.98%)
  - COMPLIANCE INSPECTION AND SUPPORT: 39,186 (3.36%)
  - INFORMATION TECHNOLOGY MANAGEMENT: 37,184 (3.18%)

#### occupational_series_code
- **Cardinality**: 644 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 479 (9.07% of records)
- **Top values**:
  - 0610: 55,893 (4.79%)
  - 0303: 49,115 (4.21%)
  - 0301: 46,462 (3.98%)
  - 1802: 39,186 (3.36%)
  - 2210: 37,184 (3.18%)

#### bargaining_unit
- **Cardinality**: 596 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 39.37%
- **Rare categories (<0.1%)**: 564 (4.46% of records)
- **Top values**:
  - NULL: 531,583 (45.53%)
  - ELIGIBLE BUT NOT IN A BARGAINING UNIT: 154,325 (13.22%)
  - UNKNOWN: 126,423 (10.83%)
  - DEPARTMENT OF VETERAN AFFAIRS, WASHINGTON, D.C.: 90,735 (7.77%)
  - VETERANS AFFAIRS; WASHINGTON, DC: 57,602 (4.93%)

#### agency_subelement_code
- **Cardinality**: 549 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 420 (7.21% of records)
- **Top values**:
  - VATA: 218,625 (18.73%)
  - DD83: 60,184 (5.15%)
  - TR93: 57,083 (4.89%)
  - AG11: 44,449 (3.81%)
  - HSBC: 37,017 (3.17%)

#### agency_subelement
- **Cardinality**: 533 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 402 (7.15% of records)
- **Top values**:
  - VETERANS HEALTH ADMINISTRATION: 218,625 (18.73%)
  - MILITARY TREATMENT FACILITIES UNDER DHA: 60,184 (5.15%)
  - INTERNAL REVENUE SERVICE: 57,083 (4.89%)
  - FOREST SERVICE: 44,449 (3.81%)
  - TRANSPORTATION SECURITY ADMINISTRATION: 37,017 (3.17%)

#### bargaining_unit_code
- **Cardinality**: 530 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 39.37%
- **Rare categories (<0.1%)**: 496 (4.79% of records)
- **Top values**:
  - NULL: 531,591 (45.53%)
  - 7777: 154,325 (13.22%)
  - 8888: 126,423 (10.83%)
  - 1272: 92,919 (7.96%)
  - 1276: 51,505 (4.41%)

#### consolidated_statistical_area
- **Cardinality**: 358 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 38.31%
- **Rare categories (<0.1%)**: 258 (6.62% of records)
- **Top values**:
  - NULL: 631,970 (54.13%)
  - WASHINGTON-BALTIMORE-ARLINGTON, DC-MD-VA-WV-PA: 68,972 (5.91%)
  - NO DATA REPORTED: 53,577 (4.59%)
  - WASHINGTON-BALTIMORE-ARLINGTON, DC-MD-VA-WV-PA COMBINED STATISTICAL AREA: 42,568 (3.65%)
  - NEW YORK-NEWARK, NY-NJ-CT-PA COMBINED STATISTICAL AREA: 9,628 (0.82%)

#### duty_station_county_code
- **Cardinality**: 309 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 27.61%
- **Rare categories (<0.1%)**: 222 (2.69% of records)
- **Top values**:
  - NULL: 535,111 (45.83%)
  - 001: 85,732 (7.34%)
  - 031: 32,406 (2.78%)
  - 003: 16,329 (1.40%)
  - 019: 15,537 (1.33%)

#### consolidated_statistical_area_code
- **Cardinality**: 208 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 43.93%
- **Rare categories (<0.1%)**: 134 (3.36% of records)
- **Top values**:
  - NULL: 685,819 (58.74%)
  - 548: 111,525 (9.55%)
  - 408: 19,011 (1.63%)
  - 122: 16,404 (1.41%)
  - 348: 14,646 (1.25%)

#### pay_plan_code
- **Cardinality**: 165 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 127 (2.15% of records)
- **Top values**:
  - GS: 737,417 (63.16%)
  - WG: 95,085 (8.14%)
  - AD: 45,887 (3.93%)
  - GL: 37,806 (3.24%)
  - SV: 36,996 (3.17%)

#### pay_plan
- **Cardinality**: 164 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 124 (2.02% of records)
- **Top values**:
  - GENERAL SCHEDULE: 737,417 (63.16%)
  - NONSUPERVISORY PAY SCHEDULES - FEDERAL WAGE SYSTEM: 95,085 (8.14%)
  - ADMINISTRATIVELY DETERMINED RATES, NOT ELSEWHERE SPECIFIED: 45,887 (3.93%)
  - TRANSPORTATION SECURITY ADMINISTRATION EMPLOYEES OTHER THAN EXECUTIVES: 36,996 (3.17%)
  - NURSING: 35,297 (3.02%)

#### grade
- **Cardinality**: 162 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 138 (1.19% of records)
- **Top values**:
  - 05: 170,858 (14.63%)
  - 07: 124,947 (10.70%)
  - 09: 95,705 (8.20%)
  - 04: 89,636 (7.68%)
  - 11: 86,413 (7.40%)

#### agency
- **Cardinality**: 131 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 101 (1.23% of records)
- **Top values**:
  - DEPARTMENT OF VETERANS AFFAIRS: 238,816 (20.45%)
  - DEPARTMENT OF DEFENSE: 127,483 (10.92%)
  - DEPARTMENT OF HOMELAND SECURITY: 112,969 (9.68%)
  - DEPARTMENT OF THE ARMY: 98,986 (8.48%)
  - DEPARTMENT OF THE NAVY: 85,209 (7.30%)

#### agency_code
- **Cardinality**: 129 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 99 (1.23% of records)
- **Top values**:
  - VA: 238,816 (20.45%)
  - DD: 127,483 (10.92%)
  - HS: 112,969 (9.68%)
  - AR: 98,986 (8.48%)
  - NV: 85,209 (7.30%)

#### department
- **Cardinality**: 128 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 101 (1.23% of records)
- **Top values**:
  - DEPARTMENT OF DEFENSE: 396,624 (33.97%)
  - DEPARTMENT OF VETERANS AFFAIRS: 238,816 (20.45%)
  - DEPARTMENT OF HOMELAND SECURITY: 112,969 (9.68%)
  - DEPARTMENT OF AGRICULTURE: 70,674 (6.05%)
  - DEPARTMENT OF THE INTERIOR: 64,737 (5.54%)

#### department_code
- **Cardinality**: 127 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 100 (1.23% of records)
- **Top values**:
  - DOD: 396,624 (33.97%)
  - VA: 238,816 (20.45%)
  - HS: 112,969 (9.68%)
  - AG: 70,674 (6.05%)
  - IN: 64,737 (5.54%)

#### duty_station_state_country_territory_code
- **Cardinality**: 127 (HIGH)
- **Total records**: 1,167,556
- **Null %**: 27.15%
- **Rare categories (<0.1%)**: 74 (0.07% of records)
- **Top values**:
  - NULL: 526,459 (45.09%)
  - 11: 67,314 (5.77%)
  - 06: 50,917 (4.36%)
  - 48: 40,742 (3.49%)
  - 24: 30,903 (2.65%)

#### step_or_rate_type
- **Cardinality**: 84 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 70 (0.25% of records)
- **Top values**:
  - RATE 01: 662,322 (56.73%)
  - RATE 00: 170,365 (14.59%)
  - RATE 10: 70,279 (6.02%)
  - RATE 05: 46,639 (3.99%)
  - RATE 04: 38,246 (3.28%)

#### step_or_rate_type_code
- **Cardinality**: 83 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 69 (0.25% of records)
- **Top values**:
  - 01: 662,322 (56.73%)
  - 00: 170,365 (14.59%)
  - 10: 70,279 (6.02%)
  - 05: 46,639 (3.99%)
  - 04: 38,246 (3.28%)

#### personnel_action_effective_date_yyyymm
- **Cardinality**: 77 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 21 (0.06% of records)
- **Top values**:
  - 202207: 40,513 (3.47%)
  - 202208: 39,881 (3.42%)
  - 202307: 37,768 (3.23%)
  - 202209: 36,849 (3.16%)
  - 202305: 34,386 (2.95%)

#### locality_pay_area
- **Cardinality**: 74 
- **Total records**: 1,167,556
- **Null %**: 27.15%
- **Rare categories (<0.1%)**: 19 (0.91% of records)
- **Top values**:
  - NULL: 526,452 (45.09%)
  - REST OF THE UNITED STATES AND ITS TERRITORIES AND POSSESSIONS: 231,133 (19.80%)
  - WASHINGTON-BALTIMORE-ARLINGTON, DC-MD-VA-WV-PA: 112,025 (9.59%)
  - NEW YORK-NEWARK, NY-NJ-CT-PA: 19,850 (1.70%)
  - ATLANTA-ATHENS-CLARKE COUNTY-SANDY SPRINGS, GA-AL: 16,602 (1.42%)

#### occupational_group
- **Cardinality**: 61 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 19 (0.81% of records)
- **Top values**:
  - MEDICAL, HOSPITAL, DENTAL, AND PUBLIC HEALTH GROUP: 211,290 (18.10%)
  - GENERAL ADMINISTRATIVE, CLERICAL, AND OFFICE SERVICES GROUP: 156,163 (13.38%)
  - INVESTIGATION GROUP: 95,258 (8.16%)
  - LEGAL AND KINDRED GROUP: 75,973 (6.51%)
  - BIOLOGICAL SCIENCES GROUP: 70,304 (6.02%)

#### occupational_group_code
- **Cardinality**: 61 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 19 (0.81% of records)
- **Top values**:
  - 06: 211,290 (18.10%)
  - 03: 156,163 (13.38%)
  - 18: 95,258 (8.16%)
  - 09: 75,973 (6.51%)
  - 04: 70,304 (6.02%)

#### locality_pay_area_code
- **Cardinality**: 60 
- **Total records**: 1,167,556
- **Null %**: 27.15%
- **Rare categories (<0.1%)**: 8 (0.35% of records)
- **Top values**:
  - NULL: 526,434 (45.09%)
  - ZX: 231,134 (19.80%)
  - WA: 112,044 (9.60%)
  - NY: 19,850 (1.70%)
  - AT: 16,604 (1.42%)

#### source_file
- **Cardinality**: 56 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - accessions_202207_4: 45,000 (3.85%)
  - accessions_202208_4: 39,508 (3.38%)
  - accessions_202307_4: 39,312 (3.37%)
  - accessions_202406_4: 38,304 (3.28%)
  - accessions_202305_4: 34,188 (2.93%)

#### duty_station_state
- **Cardinality**: 53 
- **Total records**: 1,167,556
- **Null %**: 27.15%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - NULL: 526,452 (45.09%)
  - DISTRICT OF COLUMBIA: 67,314 (5.77%)
  - CALIFORNIA: 50,917 (4.36%)
  - TEXAS: 40,742 (3.49%)
  - MARYLAND: 30,903 (2.65%)

#### duty_station_state_abbreviation
- **Cardinality**: 53 
- **Total records**: 1,167,556
- **Null %**: 27.15%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - NULL: 526,459 (45.09%)
  - DC: 67,314 (5.77%)
  - CA: 50,917 (4.36%)
  - TX: 40,742 (3.49%)
  - MD: 30,903 (2.65%)

#### education_level
- **Cardinality**: 24 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 6 (0.37% of records)
- **Top values**:
  - HIGH SCHOOL GRADUATE OR CERTIFICATE OF EQUIVALENCY: 450,267 (38.56%)
  - BACHELOR'S DEGREE: 255,721 (21.90%)
  - MASTER'S DEGREE: 157,509 (13.49%)
  - ASSOCIATE DEGREE: 64,244 (5.50%)
  - DOCTORATE DEGREE: 40,971 (3.51%)

#### education_level_code
- **Cardinality**: 23 
- **Total records**: 1,167,556
- **Null %**: 0.02%
- **Rare categories (<0.1%)**: 5 (0.28% of records)
- **Top values**:
  - 04: 450,267 (38.56%)
  - 13: 255,721 (21.90%)
  - 17: 157,509 (13.49%)
  - 10: 64,244 (5.50%)
  - 21: 40,971 (3.51%)

#### appointment_type
- **Cardinality**: 20 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 6 (0.16% of records)
- **Top values**:
  - CAREER-CONDITIONAL (COMPETITIVE SERVICE PERMANENT): 447,175 (38.30%)
  - OTHER (EXCEPTED SERVICE PERMANENT): 240,026 (20.56%)
  - NONPERMANENT (COMPETITTIVE SERVICE NONPERMANENT): 125,817 (10.78%)
  - CAREER (COMPETITIVE SERVICE PERMANENT): 105,550 (9.04%)
  - OTHER (EXCEPTED SERVICE NONPERMANENT): 104,734 (8.97%)

#### appointment_type_code
- **Cardinality**: 20 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 6 (0.16% of records)
- **Top values**:
  - 15: 447,175 (38.30%)
  - 38: 240,026 (20.56%)
  - 20: 125,817 (10.78%)
  - 10: 105,550 (9.04%)
  - 48: 104,734 (8.97%)

#### age_bracket
- **Cardinality**: 11 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **INVALID VALUES (per OPM)**: 11 - 25-29, 30-34, 20-24, 35-39, 40-44, 45-49, 50-54, 55-59, 60-64, 65 OR MORE
- **OPM Domain**: Validated against official values
- **Top values**:
  - 25-29: 181,931 (15.58%)
  - 30-34: 171,837 (14.72%)
  - 20-24: 157,312 (13.47%)
  - 35-39: 152,570 (13.07%)
  - 40-44: 135,657 (11.62%)

#### work_schedule
- **Cardinality**: 10 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 4 (0.01% of records)
- **INVALID VALUES (per OPM)**: 9 - FULL-TIME, INTERMITTENT, FULL-TIME SEASONAL, PART-TIME, INTERMITTENT SEASONAL, PART-TIME SEASONAL, PART-TIME JOB SHARER, NO DATA REPORTED, BAYLOR PLAN
- **OPM Domain**: Validated against official values
- **Top values**:
  - FULL-TIME: 1,017,849 (87.18%)
  - INTERMITTENT: 54,871 (4.70%)
  - FULL-TIME SEASONAL: 43,571 (3.73%)
  - PART-TIME: 41,658 (3.57%)
  - INTERMITTENT SEASONAL: 6,237 (0.53%)

#### work_schedule_code
- **Cardinality**: 9 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 3 (0.01% of records)
- **INVALID VALUES (per OPM)**: 4 - G, J, Q, B
- **OPM Domain**: Validated against official values
- **Top values**:
  - F: 1,017,849 (87.18%)
  - I: 54,871 (4.70%)
  - G: 43,571 (3.73%)
  - P: 41,658 (3.57%)
  - J: 6,237 (0.53%)

#### occupational_category
- **Cardinality**: 8 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 2 (0.10% of records)
- **INVALID VALUES (per OPM)**: 7 - ADMINISTRATIVE, PROFESSIONAL, TECHNICAL, CLERICAL, BLUE COLLAR, OTHER WHITE COLLAR, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - ADMINISTRATIVE: 318,858 (27.31%)
  - PROFESSIONAL: 278,031 (23.81%)
  - TECHNICAL: 225,821 (19.34%)
  - CLERICAL: 153,975 (13.19%)
  - BLUE COLLAR: 113,617 (9.73%)

#### supervisory_status
- **Cardinality**: 8 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 2 (0.01% of records)
- **INVALID VALUES (per OPM)**: 7 - ALL OTHER POSITIONS, SUPERVISOR OR MANAGER, SUPERVISOR (CSRA), MANAGEMENT OFFICIAL (CSRA), LEADER, TEAM LEADER, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - ALL OTHER POSITIONS: 1,116,605 (95.64%)
  - SUPERVISOR OR MANAGER: 35,091 (3.01%)
  - SUPERVISOR (CSRA): 6,772 (0.58%)
  - MANAGEMENT OFFICIAL (CSRA): 3,479 (0.30%)
  - LEADER: 3,280 (0.28%)

#### occupational_category_code
- **Cardinality**: 7 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.10% of records)
- **INVALID VALUES (per OPM)**: 1 - B
- **OPM Domain**: Validated against official values
- **Top values**:
  - A: 318,858 (27.31%)
  - P: 278,031 (23.81%)
  - T: 225,821 (19.34%)
  - C: 153,975 (13.19%)
  - B: 113,617 (9.73%)

#### pay_basis
- **Cardinality**: 7 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.00% of records)
- **INVALID VALUES (per OPM)**: 6 - PER ANNUM, PER HOUR, PER DIEM, SCHOOL YEAR, WITHOUT COMPENSATION, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - PER ANNUM: 1,029,344 (88.16%)
  - PER HOUR: 124,239 (10.64%)
  - PER DIEM: 7,521 (0.64%)
  - NULL: 2,445 (0.21%)
  - SCHOOL YEAR: 2,268 (0.19%)

#### stem_occupation_type
- **Cardinality**: 7 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.10% of records)
- **INVALID VALUES (per OPM)**: 7 - ALL OTHER OCCUPATIONS, HEALTH OCCUPATIONS, SCIENCE OCCUPATIONS, TECHNOLOGY OCCUPATIONS, ENGINEERING OCCUPATIONS, MATHEMATICS OCCUPATIONS, UNSPECIFIED
- **OPM Domain**: Validated against official values
- **Top values**:
  - ALL OTHER OCCUPATIONS: 920,630 (78.85%)
  - HEALTH OCCUPATIONS: 115,933 (9.93%)
  - SCIENCE OCCUPATIONS: 50,824 (4.35%)
  - TECHNOLOGY OCCUPATIONS: 37,184 (3.18%)
  - ENGINEERING OCCUPATIONS: 32,579 (2.79%)

#### supervisory_status_code
- **Cardinality**: 7 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.01% of records)
- **INVALID VALUES (per OPM)**: 3 - 8, 6, 7
- **OPM Domain**: Validated against official values
- **Top values**:
  - 8: 1,116,605 (95.64%)
  - 2: 35,091 (3.01%)
  - 4: 6,772 (0.58%)
  - 5: 3,479 (0.30%)
  - 6: 3,280 (0.28%)

#### education_level_bracket
- **Cardinality**: 6 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **INVALID VALUES (per OPM)**: 6 - HIGH SCHOOL OR LESS, BACHELORS DEGREE, MASTERS OR PROFESSIONAL DEGREE, SOME COLLEGE OR ASSOCIATES DEGREE, DOCTORATE DEGREE, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - HIGH SCHOOL OR LESS: 467,051 (40.00%)
  - BACHELORS DEGREE: 264,320 (22.64%)
  - MASTERS OR PROFESSIONAL DEGREE: 200,634 (17.18%)
  - SOME COLLEGE OR ASSOCIATES DEGREE: 174,514 (14.95%)
  - DOCTORATE DEGREE: 43,367 (3.71%)

#### pay_basis_code
- **Cardinality**: 6 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **INVALID VALUES (per OPM)**: 2 - SY, WC
- **OPM Domain**: Validated against official values
- **Top values**:
  - PA: 1,029,344 (88.16%)
  - PH: 124,239 (10.64%)
  - PD: 7,521 (0.64%)
  - NULL: 2,452 (0.21%)
  - SY: 2,268 (0.19%)

#### position_occupied
- **Cardinality**: 6 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 3 (0.08% of records)
- **INVALID VALUES (per OPM)**: 5 - COMPETITIVE SERVICE, EXCEPTED SERVICE, SES GENERAL, SES CAREER RESERVED, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - COMPETITIVE SERVICE: 678,748 (58.13%)
  - EXCEPTED SERVICE: 485,959 (41.62%)
  - SES GENERAL: 1,921 (0.16%)
  - SES CAREER RESERVED: 770 (0.07%)
  - NULL: 151 (0.01%)

#### tenure
- **Cardinality**: 6 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.00% of records)
- **INVALID VALUES (per OPM)**: 5 - TENURE GROUP 2 - CAREER-CONDITIONAL OR OTHER APPT THAT IS CONDITIONAL OR REQUIRES PROBATIONARY OR TRIAL PERIOD, NO TENURE GROUP - EMPLOYEES (E.G., TEMPORARIES OR SES) NOT IN TENURE GROUPS 1, 2, OR 3 FOR RIF PURPOSES, TENURE GROUP 1 - CAREER OR SERVING AN APPOINTMENT CARRYING NO RESTRICTION OR CONDITION, TENURE GROUP 3 - TAPER/TERM OR PROVISIONAL OR APPTS W/OUT TIME LIMIT BUT NOT ACTUALLY OR POTENTIALLY PERMANENT, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - TENURE GROUP 2 - CAREER-CONDITIONAL OR OTHER APPT THAT IS CONDITIONAL OR REQUIRES PROBATIONARY OR TRIAL PERIOD: 673,755 (57.71%)
  - NO TENURE GROUP - EMPLOYEES (E.G., TEMPORARIES OR SES) NOT IN TENURE GROUPS 1, 2, OR 3 FOR RIF PURPOSES: 206,139 (17.66%)
  - TENURE GROUP 1 - CAREER OR SERVING AN APPOINTMENT CARRYING NO RESTRICTION OR CONDITION: 180,402 (15.45%)
  - TENURE GROUP 3 - TAPER/TERM OR PROVISIONAL OR APPTS W/OUT TIME LIMIT BUT NOT ACTUALLY OR POTENTIALLY PERMANENT: 105,978 (9.08%)
  - NULL: 1,274 (0.11%)

#### accession_category
- **Cardinality**: 5 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - NEW HIRE - COMPETITIVE SERVICE APPOINTMENT: 585,010 (50.11%)
  - NEW HIRE - EXCEPTED SERVICE APPOINTMENT: 484,532 (41.50%)
  - TRANSFER IN - INDIVIDUAL TRANSFER: 53,482 (4.58%)
  - TRANSFER IN - MASS TRANSFER: 42,280 (3.62%)
  - NEW HIRE - SENIOR EXECUTIVE SERVICE (SES) APPT: 2,252 (0.19%)

#### accession_category_code
- **Cardinality**: 5 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - AC: 585,010 (50.11%)
  - AD: 484,532 (41.50%)
  - AA: 53,482 (4.58%)
  - AB: 42,280 (3.62%)
  - AE: 2,252 (0.19%)

#### bargaining_unit_status
- **Cardinality**: 5 
- **Total records**: 1,167,556
- **Null %**: 27.43%
- **Rare categories (<0.1%)**: 1 (0.02% of records)
- **INVALID VALUES (per OPM)**: 4 - ELIGIBLE_IN_BU, ELIGIBLE_NOT_IN_BU, NOT_ELIGIBLE, UNKNOWN
- **OPM Domain**: Validated against official values
- **Top values**:
  - NULL: 531,375 (45.51%)
  - ELIGIBLE_IN_BU: 355,217 (30.42%)
  - ELIGIBLE_NOT_IN_BU: 154,325 (13.22%)
  - NOT_ELIGIBLE: 126,423 (10.83%)
  - UNKNOWN: 216 (0.02%)

#### pathways_group
- **Cardinality**: 5 
- **Total records**: 1,167,556
- **Null %**: 94.55%
- **Rare categories (<0.1%)**: 1 (0.10% of records)
- **INVALID VALUES (per OPM)**: 4 - INTERN, STUDENT TRAINEE, RECENT GRAD, PMF
- **OPM Domain**: Validated against official values
- **Top values**:
  - NULL: 1,124,597 (96.32%)
  - INTERN: 19,013 (1.63%)
  - STUDENT TRAINEE: 13,884 (1.19%)
  - RECENT GRAD: 8,934 (0.77%)
  - PMF: 1,128 (0.10%)

#### position_occupied_code
- **Cardinality**: 5 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 2 (0.08% of records)
- **OPM Domain**: Validated against official values
- **Top values**:
  - 1: 678,748 (58.13%)
  - 2: 485,959 (41.62%)
  - 3: 1,921 (0.16%)
  - 4: 770 (0.07%)
  - NULL: 158 (0.01%)

#### tenure_code
- **Cardinality**: 5 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **INVALID VALUES (per OPM)**: 1 - 0
- **OPM Domain**: Validated against official values
- **Top values**:
  - 2: 673,755 (57.71%)
  - 0: 206,139 (17.66%)
  - 1: 180,402 (15.45%)
  - 3: 105,978 (9.08%)
  - NULL: 1,282 (0.11%)

#### flsa_category
- **Cardinality**: 4 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.00% of records)
- **INVALID VALUES (per OPM)**: 3 - NONEXEMPT EMPLOYEE, EXEMPT EMPLOYEE, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - NONEXEMPT EMPLOYEE: 695,042 (59.53%)
  - EXEMPT EMPLOYEE: 471,139 (40.35%)
  - NO DATA REPORTED: 1,352 (0.12%)
  - NULL: 23 (0.00%)

#### stem_occupation
- **Cardinality**: 4 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.10% of records)
- **INVALID VALUES (per OPM)**: 4 - ALL OTHER OCCUPATIONS, STEM OCCUPATIONS, HEALTH OCCUPATIONS, UNSPECIFIED
- **OPM Domain**: Validated against official values
- **Top values**:
  - ALL OTHER OCCUPATIONS: 920,630 (78.85%)
  - STEM OCCUPATIONS: 129,872 (11.12%)
  - HEALTH OCCUPATIONS: 115,933 (9.93%)
  - UNSPECIFIED: 1,121 (0.10%)

#### flsa_category_code
- **Cardinality**: 3 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **OPM Domain**: Validated against official values
- **Top values**:
  - N: 695,042 (59.53%)
  - E: 471,139 (40.35%)
  - NULL: 1,375 (0.12%)

#### cfo_act_agency_indicator
- **Cardinality**: 2 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **INVALID VALUES (per OPM)**: 2 - CFO ACT AGENCY, OTHER AGENCY
- **OPM Domain**: Validated against official values
- **Top values**:
  - CFO ACT AGENCY: 1,146,169 (98.17%)
  - OTHER AGENCY: 21,387 (1.83%)

#### duty_station_country
- **Cardinality**: 2 
- **Total records**: 1,167,556
- **Null %**: 27.15%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - UNITED STATES: 640,934 (54.90%)
  - NULL: 526,622 (45.10%)

#### duty_station_country_code
- **Cardinality**: 2 
- **Total records**: 1,167,556
- **Null %**: 27.15%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - US: 640,934 (54.90%)
  - NULL: 526,622 (45.10%)

#### nsftp_indicator
- **Cardinality**: 2 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **OPM Domain**: Validated against official values
- **Top values**:
  - Y: 785,454 (67.27%)
  - N: 382,102 (32.73%)

#### veteran_indicator
- **Cardinality**: 2 
- **Total records**: 1,167,556
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **OPM Domain**: Validated against official values
- **Top values**:
  - N: 902,623 (77.31%)
  - Y: 264,933 (22.69%)

### Separations (65 columns)

#### duty_station_code
- **Cardinality**: 14688 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 26.85%
- **Rare categories (<0.1%)**: 14587 (27.11% of records)
- **Top values**:
  - NULL: 541,008 (43.62%)
  - 110010001: 79,957 (6.45%)
  - 426540101: 8,220 (0.66%)
  - 294120095: 7,751 (0.62%)
  - 240130031: 7,000 (0.56%)

#### duty_station_city
- **Cardinality**: 9947 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 27.04%
- **Rare categories (<0.1%)**: 9843 (25.41% of records)
- **Top values**:
  - NULL: 545,310 (43.96%)
  - WASHINGTON: 80,048 (6.45%)
  - ATLANTA: 10,230 (0.82%)
  - KANSAS CITY: 8,487 (0.68%)
  - PHILADELPHIA: 8,228 (0.66%)

#### core_based_statistical_area
- **Cardinality**: 1824 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 29.38%
- **Rare categories (<0.1%)**: 1723 (16.53% of records)
- **Top values**:
  - NULL: 585,885 (47.23%)
  - WASHINGTON-ARLINGTON-ALEXANDRIA, DC-VA-MD-WV METROPOLITAN STATISTICAL AREA: 130,680 (10.54%)
  - ATLANTA-SANDY SPRINGS-ROSWELL, GA: 14,117 (1.14%)
  - NEW YORK-NEWARK-JERSEY CITY, NY-NJ: 13,676 (1.10%)
  - DALLAS-FORT WORTH-ARLINGTON, TX: 9,307 (0.75%)

#### duty_station_county
- **Cardinality**: 1776 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 27.23%
- **Rare categories (<0.1%)**: 1659 (16.42% of records)
- **Top values**:
  - NULL: 549,116 (44.27%)
  - DISTRICT OF COLUMBIA: 80,665 (6.50%)
  - MONTGOMERY: 24,399 (1.97%)
  - PRINCE GEORGE'S: 11,641 (0.94%)
  - DE KALB: 10,820 (0.87%)

#### core_based_statistical_area_code
- **Cardinality**: 999 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 29.37%
- **Rare categories (<0.1%)**: 906 (11.59% of records)
- **Top values**:
  - NULL: 585,591 (47.21%)
  - 47900: 130,675 (10.53%)
  - 35620: 19,899 (1.60%)
  - 12060: 19,107 (1.54%)
  - 19100: 13,536 (1.09%)

#### personnel_office_identifier_code
- **Cardinality**: 825 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 27.14%
- **Rare categories (<0.1%)**: 663 (17.40% of records)
- **Top values**:
  - NULL: 547,192 (44.11%)
  - 1798: 19,353 (1.56%)
  - 2753: 17,674 (1.42%)
  - 2862: 10,152 (0.82%)
  - 1816: 10,003 (0.81%)

#### bargaining_unit
- **Cardinality**: 699 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 40.62%
- **Rare categories (<0.1%)**: 663 (4.69% of records)
- **Top values**:
  - NULL: 547,572 (44.14%)
  - UNKNOWN: 202,407 (16.32%)
  - ELIGIBLE BUT NOT IN A BARGAINING UNIT: 151,188 (12.19%)
  - DEPARTMENT OF VETERAN AFFAIRS, WASHINGTON, D.C.: 67,088 (5.41%)
  - INTERNAL REVENUE SERVICE; WASHINGTON, DC: 45,025 (3.63%)

#### occupational_series_code
- **Cardinality**: 669 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 0.12%
- **Rare categories (<0.1%)**: 508 (10.29% of records)
- **Top values**:
  - 0301: 65,746 (5.30%)
  - 0303: 49,990 (4.03%)
  - 2210: 45,454 (3.66%)
  - 0343: 42,537 (3.43%)
  - 0610: 42,140 (3.40%)

#### occupational_series
- **Cardinality**: 666 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 505 (10.36% of records)
- **Top values**:
  - MISCELLANEOUS ADMINISTRATION AND PROGRAM: 65,746 (5.30%)
  - MISCELLANEOUS CLERK AND ASSISTANT: 49,990 (4.03%)
  - INFORMATION TECHNOLOGY MANAGEMENT: 45,454 (3.66%)
  - MANAGEMENT AND PROGRAM ANALYSIS: 42,537 (3.43%)
  - NURSE: 42,140 (3.40%)

#### bargaining_unit_code
- **Cardinality**: 597 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 40.62%
- **Rare categories (<0.1%)**: 557 (5.08% of records)
- **Top values**:
  - NULL: 547,592 (44.15%)
  - 8888: 202,407 (16.32%)
  - 7777: 151,188 (12.19%)
  - 1272: 69,177 (5.58%)
  - 1724: 45,029 (3.63%)

#### agency_subelement_code
- **Cardinality**: 557 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 423 (8.78% of records)
- **Top values**:
  - VATA: 183,675 (14.81%)
  - TR93: 67,165 (5.41%)
  - AG11: 40,588 (3.27%)
  - HSBC: 34,750 (2.80%)
  - IN10: 32,688 (2.64%)

#### agency_subelement
- **Cardinality**: 540 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 399 (8.15% of records)
- **Top values**:
  - VETERANS HEALTH ADMINISTRATION: 183,675 (14.81%)
  - INTERNAL REVENUE SERVICE: 67,165 (5.41%)
  - FOREST SERVICE: 40,588 (3.27%)
  - TRANSPORTATION SECURITY ADMINISTRATION: 34,750 (2.80%)
  - NATIONAL PARK SERVICE: 32,688 (2.64%)

#### consolidated_statistical_area
- **Cardinality**: 357 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 32.17%
- **Rare categories (<0.1%)**: 265 (6.44% of records)
- **Top values**:
  - NULL: 619,238 (49.92%)
  - WASHINGTON-BALTIMORE-ARLINGTON, DC-MD-VA-WV-PA: 111,253 (8.97%)
  - NO DATA REPORTED: 78,292 (6.31%)
  - WASHINGTON-BALTIMORE-ARLINGTON, DC-MD-VA-WV-PA COMBINED STATISTICAL AREA: 33,449 (2.70%)
  - NEW YORK-NEWARK, NY-NJ-CT-PA: 14,663 (1.18%)

#### duty_station_county_code
- **Cardinality**: 316 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 27.23%
- **Rare categories (<0.1%)**: 230 (2.89% of records)
- **Top values**:
  - NULL: 549,127 (44.27%)
  - 001: 100,913 (8.14%)
  - 031: 40,762 (3.29%)
  - 033: 21,071 (1.70%)
  - 003: 16,922 (1.36%)

#### grade
- **Cardinality**: 217 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 0.12%
- **Rare categories (<0.1%)**: 187 (1.14% of records)
- **Top values**:
  - 12: 129,311 (10.42%)
  - 13: 121,592 (9.80%)
  - 05: 107,899 (8.70%)
  - 11: 103,676 (8.36%)
  - 04: 88,720 (7.15%)

#### consolidated_statistical_area_code
- **Cardinality**: 208 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 38.14%
- **Rare categories (<0.1%)**: 136 (3.43% of records)
- **Top values**:
  - NULL: 697,696 (56.25%)
  - 548: 144,713 (11.67%)
  - 408: 21,968 (1.77%)
  - 122: 19,759 (1.59%)
  - 348: 14,559 (1.17%)

#### duty_station_state_country_territory_code
- **Cardinality**: 188 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 26.85%
- **Rare categories (<0.1%)**: 135 (0.10% of records)
- **Top values**:
  - NULL: 541,008 (43.62%)
  - 11: 80,665 (6.50%)
  - 06: 52,734 (4.25%)
  - 24: 46,775 (3.77%)
  - 48: 43,080 (3.47%)

#### pay_plan_code
- **Cardinality**: 177 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 0.12%
- **Rare categories (<0.1%)**: 138 (2.64% of records)
- **Top values**:
  - GS: 812,020 (65.46%)
  - WG: 82,152 (6.62%)
  - AD: 43,517 (3.51%)
  - SV: 34,333 (2.77%)
  - GG: 32,420 (2.61%)

#### pay_plan
- **Cardinality**: 176 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 135 (2.54% of records)
- **Top values**:
  - GENERAL SCHEDULE: 812,020 (65.46%)
  - NONSUPERVISORY PAY SCHEDULES - FEDERAL WAGE SYSTEM: 82,152 (6.62%)
  - ADMINISTRATIVELY DETERMINED RATES, NOT ELSEWHERE SPECIFIED: 43,517 (3.51%)
  - TRANSPORTATION SECURITY ADMINISTRATION EMPLOYEES OTHER THAN EXECUTIVES: 34,333 (2.77%)
  - GRADES SIMILAR TO GENERAL SCHEDULE: 32,420 (2.61%)

#### agency
- **Cardinality**: 133 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 101 (1.33% of records)
- **Top values**:
  - DEPARTMENT OF VETERANS AFFAIRS: 203,392 (16.40%)
  - DEPARTMENT OF THE ARMY: 127,750 (10.30%)
  - DEPARTMENT OF THE AIR FORCE: 104,044 (8.39%)
  - DEPARTMENT OF THE NAVY: 103,654 (8.36%)
  - DEPARTMENT OF HOMELAND SECURITY: 97,011 (7.82%)

#### duty_station_country
- **Cardinality**: 133 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 26.86%
- **Rare categories (<0.1%)**: 131 (0.06% of records)
- **Top values**:
  - UNITED STATES: 698,448 (56.31%)
  - NULL: 541,218 (43.63%)
  - GERMANY: 35 (0.00%)
  - SOUTH AFRICA: 23 (0.00%)
  - THAILAND: 20 (0.00%)

#### duty_station_country_code
- **Cardinality**: 132 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 26.86%
- **Rare categories (<0.1%)**: 130 (0.06% of records)
- **Top values**:
  - US: 698,447 (56.31%)
  - NULL: 541,235 (43.63%)
  - GM: 35 (0.00%)
  - SF: 23 (0.00%)
  - TH: 20 (0.00%)

#### agency_code
- **Cardinality**: 131 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 99 (1.33% of records)
- **Top values**:
  - VA: 203,392 (16.40%)
  - AR: 127,750 (10.30%)
  - AF: 104,044 (8.39%)
  - NV: 103,654 (8.36%)
  - HS: 97,011 (7.82%)

#### department
- **Cardinality**: 130 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 101 (1.34% of records)
- **Top values**:
  - DEPARTMENT OF DEFENSE: 428,727 (34.56%)
  - DEPARTMENT OF VETERANS AFFAIRS: 203,392 (16.40%)
  - DEPARTMENT OF HOMELAND SECURITY: 97,011 (7.82%)
  - DEPARTMENT OF AGRICULTURE: 78,020 (6.29%)
  - DEPARTMENT OF THE TREASURY: 75,280 (6.07%)

#### department_code
- **Cardinality**: 129 (HIGH)
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 100 (1.34% of records)
- **Top values**:
  - DOD: 428,727 (34.56%)
  - VA: 203,392 (16.40%)
  - HS: 97,011 (7.82%)
  - AG: 78,020 (6.29%)
  - TR: 75,280 (6.07%)

#### step_or_rate_type
- **Cardinality**: 95 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 79 (0.51% of records)
- **Top values**:
  - RATE 01: 265,497 (21.40%)
  - RATE 00: 198,415 (16.00%)
  - RATE 10: 156,389 (12.61%)
  - RATE 02: 102,423 (8.26%)
  - RATE 05: 98,556 (7.95%)

#### step_or_rate_type_code
- **Cardinality**: 94 
- **Total records**: 1,240,407
- **Null %**: 0.12%
- **Rare categories (<0.1%)**: 79 (0.51% of records)
- **Top values**:
  - 01: 265,497 (21.40%)
  - 00: 198,415 (16.00%)
  - 10: 156,389 (12.61%)
  - 02: 102,423 (8.26%)
  - 05: 98,556 (7.95%)

#### personnel_action_effective_date_yyyymm
- **Cardinality**: 77 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 21 (0.25% of records)
- **Top values**:
  - 202509: 132,949 (10.72%)
  - 202512: 45,614 (3.68%)
  - 202207: 29,382 (2.37%)
  - 202212: 28,991 (2.34%)
  - 202209: 28,346 (2.29%)

#### locality_pay_area
- **Cardinality**: 74 
- **Total records**: 1,240,407
- **Null %**: 26.86%
- **Rare categories (<0.1%)**: 17 (0.76% of records)
- **Top values**:
  - NULL: 541,230 (43.63%)
  - REST OF THE UNITED STATES AND ITS TERRITORIES AND POSSESSIONS: 224,323 (18.08%)
  - WASHINGTON-BALTIMORE-ARLINGTON, DC-MD-VA-WV-PA: 145,277 (11.71%)
  - NEW YORK-NEWARK, NY-NJ-CT-PA: 23,197 (1.87%)
  - ATLANTA-ATHENS-CLARKE COUNTY-SANDY SPRINGS, GA-AL: 20,053 (1.62%)

#### occupational_group
- **Cardinality**: 61 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 17 (0.70% of records)
- **Top values**:
  - GENERAL ADMINISTRATIVE, CLERICAL, AND OFFICE SERVICES GROUP: 210,497 (16.97%)
  - MEDICAL, HOSPITAL, DENTAL, AND PUBLIC HEALTH GROUP: 165,436 (13.34%)
  - INVESTIGATION GROUP: 81,530 (6.57%)
  - LEGAL AND KINDRED GROUP: 78,279 (6.31%)
  - MISCELLANEOUS OCCUPATIONS GROUP: 67,882 (5.47%)

#### occupational_group_code
- **Cardinality**: 61 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 17 (0.70% of records)
- **Top values**:
  - 03: 210,497 (16.97%)
  - 06: 165,436 (13.34%)
  - 18: 81,530 (6.57%)
  - 09: 78,279 (6.31%)
  - 00: 67,882 (5.47%)

#### locality_pay_area_code
- **Cardinality**: 60 
- **Total records**: 1,240,407
- **Null %**: 26.86%
- **Rare categories (<0.1%)**: 7 (0.35% of records)
- **Top values**:
  - NULL: 541,229 (43.63%)
  - ZX: 224,327 (18.09%)
  - WA: 145,290 (11.71%)
  - NY: 23,197 (1.87%)
  - AT: 20,053 (1.62%)

#### source_file
- **Cardinality**: 56 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - separations_202509_5: 120,540 (9.72%)
  - separations_202601_3: 37,597 (3.03%)
  - separations_202207_4: 34,430 (2.78%)
  - separations_202210_4: 33,270 (2.68%)
  - separations_202512_4: 29,908 (2.41%)

#### duty_station_state
- **Cardinality**: 53 
- **Total records**: 1,240,407
- **Null %**: 26.86%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - NULL: 541,218 (43.63%)
  - DISTRICT OF COLUMBIA: 80,665 (6.50%)
  - CALIFORNIA: 52,733 (4.25%)
  - MARYLAND: 46,775 (3.77%)
  - TEXAS: 43,080 (3.47%)

#### duty_station_state_abbreviation
- **Cardinality**: 53 
- **Total records**: 1,240,407
- **Null %**: 26.86%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - NULL: 541,234 (43.63%)
  - DC: 80,665 (6.50%)
  - CA: 52,733 (4.25%)
  - MD: 46,775 (3.77%)
  - TX: 43,080 (3.47%)

#### education_level
- **Cardinality**: 24 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 4 (0.18% of records)
- **Top values**:
  - HIGH SCHOOL GRADUATE OR CERTIFICATE OF EQUIVALENCY: 395,800 (31.91%)
  - BACHELOR'S DEGREE: 288,762 (23.28%)
  - MASTER'S DEGREE: 194,571 (15.69%)
  - ASSOCIATE DEGREE: 68,544 (5.53%)
  - FIRST PROFESSIONAL: 42,363 (3.42%)

#### education_level_code
- **Cardinality**: 23 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 3 (0.12% of records)
- **Top values**:
  - 04: 395,800 (31.91%)
  - 13: 288,762 (23.28%)
  - 17: 194,571 (15.69%)
  - 10: 68,544 (5.53%)
  - 15: 42,363 (3.42%)

#### appointment_type
- **Cardinality**: 20 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 6 (0.11% of records)
- **Top values**:
  - CAREER (COMPETITIVE SERVICE PERMANENT): 524,545 (42.29%)
  - OTHER (EXCEPTED SERVICE PERMANENT): 221,342 (17.84%)
  - CAREER-CONDITIONAL (COMPETITIVE SERVICE PERMANENT): 185,645 (14.97%)
  - OTHER (EXCEPTED SERVICE NONPERMANENT): 90,828 (7.32%)
  - NONPERMANENT (COMPETITTIVE SERVICE NONPERMANENT): 90,170 (7.27%)

#### appointment_type_code
- **Cardinality**: 20 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 6 (0.11% of records)
- **Top values**:
  - 10: 524,545 (42.29%)
  - 38: 221,342 (17.84%)
  - 15: 185,645 (14.97%)
  - 48: 90,828 (7.32%)
  - 20: 90,170 (7.27%)

#### age_bracket
- **Cardinality**: 12 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.00% of records)
- **INVALID VALUES (per OPM)**: 12 - 60-64, 65 OR MORE, 55-59, 35-39, 30-34, 25-29, 40-44, 50-54, 45-49, 20-24
- **OPM Domain**: Validated against official values
- **Top values**:
  - 60-64: 172,983 (13.95%)
  - 65 OR MORE: 156,781 (12.64%)
  - 55-59: 143,744 (11.59%)
  - 35-39: 122,613 (9.88%)
  - 30-34: 122,053 (9.84%)

#### work_schedule
- **Cardinality**: 10 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 3 (0.06% of records)
- **INVALID VALUES (per OPM)**: 10 - FULL-TIME, INTERMITTENT, PART-TIME, FULL-TIME SEASONAL, NO DATA REPORTED, INTERMITTENT SEASONAL, PART-TIME SEASONAL, PHASED EMPLOYMENT/PHASED RETIREMENT, PART-TIME JOB SHARER, BAYLOR PLAN
- **OPM Domain**: Validated against official values
- **Top values**:
  - FULL-TIME: 1,085,711 (87.53%)
  - INTERMITTENT: 58,194 (4.69%)
  - PART-TIME: 43,919 (3.54%)
  - FULL-TIME SEASONAL: 27,991 (2.26%)
  - NO DATA REPORTED: 14,792 (1.19%)

#### work_schedule_code
- **Cardinality**: 10 
- **Total records**: 1,240,407
- **Null %**: 0.12%
- **Rare categories (<0.1%)**: 3 (0.06% of records)
- **INVALID VALUES (per OPM)**: 5 - G, J, Q, R, B
- **OPM Domain**: Validated against official values
- **Top values**:
  - F: 1,085,711 (87.53%)
  - I: 58,194 (4.69%)
  - P: 43,919 (3.54%)
  - G: 27,991 (2.26%)
  - NULL: 14,792 (1.19%)

#### pay_basis
- **Cardinality**: 9 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 2 (0.00% of records)
- **INVALID VALUES (per OPM)**: 8 - PER ANNUM, PER HOUR, NO DATA REPORTED, PER DIEM, SCHOOL YEAR, WITHOUT COMPENSATION, FEE BASIS, PIECE WORK
- **OPM Domain**: Validated against official values
- **Top values**:
  - PER ANNUM: 1,061,590 (85.58%)
  - PER HOUR: 115,359 (9.30%)
  - NULL: 38,711 (3.12%)
  - NO DATA REPORTED: 14,898 (1.20%)
  - PER DIEM: 5,847 (0.47%)

#### separation_category
- **Cardinality**: 9 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - QUIT: 493,776 (39.81%)
  - RETIREMENT - VOLUNTARY: 321,037 (25.88%)
  - TERMINATION (EXPIRED APPT/OTHER): 152,628 (12.30%)
  - TRANSFER OUT - INDIVIDUAL TRANSFER: 128,629 (10.37%)
  - OTHER SEPARATION: 72,265 (5.83%)

#### separation_category_code
- **Cardinality**: 9 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **Top values**:
  - SC: 493,776 (39.81%)
  - SD: 321,037 (25.88%)
  - SJ: 152,628 (12.30%)
  - SA: 128,629 (10.37%)
  - SL: 72,265 (5.83%)

#### occupational_category
- **Cardinality**: 8 
- **Total records**: 1,240,407
- **Null %**: 7.86%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **INVALID VALUES (per OPM)**: 7 - NO DATA REPORTED, ADMINISTRATIVE, PROFESSIONAL, TECHNICAL, BLUE COLLAR, CLERICAL, OTHER WHITE COLLAR
- **OPM Domain**: Validated against official values
- **Top values**:
  - NO DATA REPORTED: 380,764 (30.70%)
  - ADMINISTRATIVE: 229,496 (18.50%)
  - PROFESSIONAL: 161,922 (13.05%)
  - NULL: 152,097 (12.26%)
  - TECHNICAL: 149,021 (12.01%)

#### pay_basis_code
- **Cardinality**: 8 
- **Total records**: 1,240,407
- **Null %**: 0.14%
- **Rare categories (<0.1%)**: 2 (0.00% of records)
- **INVALID VALUES (per OPM)**: 3 - SY, WC, FB
- **OPM Domain**: Validated against official values
- **Top values**:
  - PA: 1,061,590 (85.58%)
  - PH: 115,359 (9.30%)
  - NULL: 53,609 (4.32%)
  - PD: 5,847 (0.47%)
  - SY: 2,344 (0.19%)

#### supervisory_status
- **Cardinality**: 8 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 2 (0.01% of records)
- **INVALID VALUES (per OPM)**: 7 - ALL OTHER POSITIONS, SUPERVISOR OR MANAGER, SUPERVISOR (CSRA), LEADER, MANAGEMENT OFFICIAL (CSRA), TEAM LEADER, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - ALL OTHER POSITIONS: 1,079,582 (87.03%)
  - SUPERVISOR OR MANAGER: 118,607 (9.56%)
  - SUPERVISOR (CSRA): 14,584 (1.18%)
  - LEADER: 11,543 (0.93%)
  - MANAGEMENT OFFICIAL (CSRA): 9,212 (0.74%)

#### occupational_category_code
- **Cardinality**: 7 
- **Total records**: 1,240,407
- **Null %**: 25.51%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **INVALID VALUES (per OPM)**: 1 - B
- **OPM Domain**: Validated against official values
- **Top values**:
  - NULL: 532,861 (42.96%)
  - A: 229,496 (18.50%)
  - P: 161,922 (13.05%)
  - T: 149,021 (12.01%)
  - B: 66,539 (5.36%)

#### stem_occupation_type
- **Cardinality**: 7 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.07% of records)
- **INVALID VALUES (per OPM)**: 7 - ALL OTHER OCCUPATIONS, HEALTH OCCUPATIONS, SCIENCE OCCUPATIONS, TECHNOLOGY OCCUPATIONS, ENGINEERING OCCUPATIONS, MATHEMATICS OCCUPATIONS, UNSPECIFIED
- **OPM Domain**: Validated against official values
- **Top values**:
  - ALL OTHER OCCUPATIONS: 983,152 (79.26%)
  - HEALTH OCCUPATIONS: 95,734 (7.72%)
  - SCIENCE OCCUPATIONS: 60,672 (4.89%)
  - TECHNOLOGY OCCUPATIONS: 45,454 (3.66%)
  - ENGINEERING OCCUPATIONS: 44,461 (3.58%)

#### supervisory_status_code
- **Cardinality**: 7 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.01% of records)
- **INVALID VALUES (per OPM)**: 3 - 8, 6, 7
- **OPM Domain**: Validated against official values
- **Top values**:
  - 8: 1,079,582 (87.03%)
  - 2: 118,607 (9.56%)
  - 4: 14,584 (1.18%)
  - 6: 11,543 (0.93%)
  - 5: 9,212 (0.74%)

#### education_level_bracket
- **Cardinality**: 6 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **INVALID VALUES (per OPM)**: 6 - HIGH SCHOOL OR LESS, BACHELORS DEGREE, MASTERS OR PROFESSIONAL DEGREE, SOME COLLEGE OR ASSOCIATES DEGREE, DOCTORATE DEGREE, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - HIGH SCHOOL OR LESS: 418,072 (33.70%)
  - BACHELORS DEGREE: 303,425 (24.46%)
  - MASTERS OR PROFESSIONAL DEGREE: 246,204 (19.85%)
  - SOME COLLEGE OR ASSOCIATES DEGREE: 212,539 (17.13%)
  - DOCTORATE DEGREE: 45,867 (3.70%)

#### position_occupied
- **Cardinality**: 6 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 2 (0.03% of records)
- **INVALID VALUES (per OPM)**: 5 - COMPETITIVE SERVICE, EXCEPTED SERVICE, SES GENERAL, SES CAREER RESERVED, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - COMPETITIVE SERVICE: 800,367 (64.52%)
  - EXCEPTED SERVICE: 432,348 (34.86%)
  - SES GENERAL: 3,876 (0.31%)
  - SES CAREER RESERVED: 3,417 (0.28%)
  - NULL: 383 (0.03%)

#### tenure
- **Cardinality**: 6 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 2 (0.01% of records)
- **INVALID VALUES (per OPM)**: 5 - TENURE GROUP 1 - CAREER OR SERVING AN APPOINTMENT CARRYING NO RESTRICTION OR CONDITION, TENURE GROUP 2 - CAREER-CONDITIONAL OR OTHER APPT THAT IS CONDITIONAL OR REQUIRES PROBATIONARY OR TRIAL PERIOD, NO TENURE GROUP - EMPLOYEES (E.G., TEMPORARIES OR SES) NOT IN TENURE GROUPS 1, 2, OR 3 FOR RIF PURPOSES, TENURE GROUP 3 - TAPER/TERM OR PROVISIONAL OR APPTS W/OUT TIME LIMIT BUT NOT ACTUALLY OR POTENTIALLY PERMANENT, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - TENURE GROUP 1 - CAREER OR SERVING AN APPOINTMENT CARRYING NO RESTRICTION OR CONDITION: 721,369 (58.16%)
  - TENURE GROUP 2 - CAREER-CONDITIONAL OR OTHER APPT THAT IS CONDITIONAL OR REQUIRES PROBATIONARY OR TRIAL PERIOD: 257,189 (20.73%)
  - NO TENURE GROUP - EMPLOYEES (E.G., TEMPORARIES OR SES) NOT IN TENURE GROUPS 1, 2, OR 3 FOR RIF PURPOSES: 176,272 (14.21%)
  - TENURE GROUP 3 - TAPER/TERM OR PROVISIONAL OR APPTS W/OUT TIME LIMIT BUT NOT ACTUALLY OR POTENTIALLY PERMANENT: 85,479 (6.89%)
  - NULL: 80 (0.01%)

#### bargaining_unit_status
- **Cardinality**: 5 
- **Total records**: 1,240,407
- **Null %**: 27.13%
- **Rare categories (<0.1%)**: 1 (0.06% of records)
- **INVALID VALUES (per OPM)**: 4 - ELIGIBLE_IN_BU, NOT_ELIGIBLE, ELIGIBLE_NOT_IN_BU, UNKNOWN
- **OPM Domain**: Validated against official values
- **Top values**:
  - NULL: 546,899 (44.09%)
  - ELIGIBLE_IN_BU: 339,220 (27.35%)
  - NOT_ELIGIBLE: 202,407 (16.32%)
  - ELIGIBLE_NOT_IN_BU: 151,188 (12.19%)
  - UNKNOWN: 693 (0.06%)

#### position_occupied_code
- **Cardinality**: 5 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.03% of records)
- **OPM Domain**: Validated against official values
- **Top values**:
  - 1: 800,367 (64.52%)
  - 2: 432,348 (34.86%)
  - 3: 3,876 (0.31%)
  - 4: 3,417 (0.28%)
  - NULL: 399 (0.03%)

#### tenure_code
- **Cardinality**: 5 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.01% of records)
- **INVALID VALUES (per OPM)**: 1 - 0
- **OPM Domain**: Validated against official values
- **Top values**:
  - 1: 721,369 (58.16%)
  - 2: 257,189 (20.73%)
  - 0: 176,272 (14.21%)
  - 3: 85,479 (6.89%)
  - NULL: 98 (0.01%)

#### flsa_category
- **Cardinality**: 4 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 2 (0.09% of records)
- **INVALID VALUES (per OPM)**: 3 - EXEMPT EMPLOYEE, NONEXEMPT EMPLOYEE, NO DATA REPORTED
- **OPM Domain**: Validated against official values
- **Top values**:
  - EXEMPT EMPLOYEE: 625,480 (50.43%)
  - NONEXEMPT EMPLOYEE: 613,818 (49.49%)
  - NO DATA REPORTED: 1,107 (0.09%)
  - NULL: 2 (0.00%)

#### stem_occupation
- **Cardinality**: 4 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.07% of records)
- **INVALID VALUES (per OPM)**: 4 - ALL OTHER OCCUPATIONS, STEM OCCUPATIONS, HEALTH OCCUPATIONS, UNSPECIFIED
- **OPM Domain**: Validated against official values
- **Top values**:
  - ALL OTHER OCCUPATIONS: 983,152 (79.26%)
  - STEM OCCUPATIONS: 160,603 (12.95%)
  - HEALTH OCCUPATIONS: 95,734 (7.72%)
  - UNSPECIFIED: 918 (0.07%)

#### flsa_category_code
- **Cardinality**: 3 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 1 (0.09% of records)
- **OPM Domain**: Validated against official values
- **Top values**:
  - E: 625,480 (50.43%)
  - N: 613,818 (49.49%)
  - NULL: 1,109 (0.09%)

#### cfo_act_agency_indicator
- **Cardinality**: 2 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **INVALID VALUES (per OPM)**: 2 - CFO ACT AGENCY, OTHER AGENCY
- **OPM Domain**: Validated against official values
- **Top values**:
  - CFO ACT AGENCY: 1,212,462 (97.75%)
  - OTHER AGENCY: 27,945 (2.25%)

#### drp_indicator
- **Cardinality**: 2 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **OPM Domain**: Validated against official values
- **Top values**:
  - N: 1,100,447 (88.72%)
  - Y: 139,960 (11.28%)

#### nsftp_indicator
- **Cardinality**: 2 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **OPM Domain**: Validated against official values
- **Top values**:
  - Y: 912,304 (73.55%)
  - N: 328,103 (26.45%)

#### veteran_indicator
- **Cardinality**: 2 
- **Total records**: 1,240,407
- **Null %**: 0.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **OPM Domain**: Validated against official values
- **Top values**:
  - N: 897,246 (72.33%)
  - Y: 343,161 (27.67%)

#### pathways_group
- **Cardinality**: 1 
- **Total records**: 1,240,407
- **Null %**: 100.00%
- **Rare categories (<0.1%)**: 0 (0.00% of records)
- **OPM Domain**: Validated against official values
- **Top values**:
  - [: 0 (0.00%)
  - {: 0 (0.00%)
  - ': 0 (0.00%)
  - v: 0 (0.00%)
  - a: 0 (0.00%)

## Code/Description Pair Analysis

### Employment: agency <-> agency_code
- Total unique pairs: 136
- **Codes with multiple descriptions**: 2

### Accessions: agency <-> agency_code
- Total unique pairs: 131
- **Codes with multiple descriptions**: 2

### Separations: agency <-> agency_code
- Total unique pairs: 133
- **Codes with multiple descriptions**: 2

### Employment: agency_subelement <-> agency_subelement_code
- Total unique pairs: 587
- **Descriptions with multiple codes**: 11
- **Codes with multiple descriptions**: 12

### Accessions: agency_subelement <-> agency_subelement_code
- Total unique pairs: 561
- **Descriptions with multiple codes**: 11
- **Codes with multiple descriptions**: 12

### Separations: agency_subelement <-> agency_subelement_code
- Total unique pairs: 571
- **Descriptions with multiple codes**: 12
- **Codes with multiple descriptions**: 14

### Employment: department <-> department_code
- Total unique pairs: 133
- **Codes with multiple descriptions**: 1

### Accessions: department <-> department_code
- Total unique pairs: 128
- **Codes with multiple descriptions**: 1

### Separations: department <-> department_code
- Total unique pairs: 130
- **Codes with multiple descriptions**: 1

### Employment: duty_station_city <-> duty_station_code
- Total unique pairs: 20671
- **Descriptions with multiple codes**: 2674
- **Codes with multiple descriptions**: 10

### Accessions: duty_station_city <-> duty_station_code
- Total unique pairs: 12615
- **Descriptions with multiple codes**: 1596
- **Codes with multiple descriptions**: 7

### Separations: duty_station_city <-> duty_station_code
- Total unique pairs: 14744
- **Descriptions with multiple codes**: 1897
- **Codes with multiple descriptions**: 56

### Employment: duty_station_county <-> duty_station_county_code
- Total unique pairs: 2982
- **Descriptions with multiple codes**: 430
- **Codes with multiple descriptions**: 165

### Accessions: duty_station_county <-> duty_station_county_code
- Total unique pairs: 2791
- **Descriptions with multiple codes**: 395
- **Codes with multiple descriptions**: 152

### Separations: duty_station_county <-> duty_station_county_code
- Total unique pairs: 2874
- **Descriptions with multiple codes**: 411
- **Codes with multiple descriptions**: 158

### Employment: duty_station_country <-> duty_station_country_code
- Total unique pairs: 173
- **Descriptions with multiple codes**: 1
- **Codes with multiple descriptions**: 1

### Accessions: duty_station_country <-> duty_station_country_code
- Total unique pairs: 2

### Separations: duty_station_country <-> duty_station_country_code
- Total unique pairs: 134
- **Descriptions with multiple codes**: 1
- **Codes with multiple descriptions**: 1

### Employment: core_based_statistical_area <-> core_based_statistical_area_code
- Total unique pairs: 2105
- **Descriptions with multiple codes**: 195
- **Codes with multiple descriptions**: 906

### Accessions: core_based_statistical_area <-> core_based_statistical_area_code
- Total unique pairs: 1955
- **Descriptions with multiple codes**: 104
- **Codes with multiple descriptions**: 868

### Separations: core_based_statistical_area <-> core_based_statistical_area_code
- Total unique pairs: 1960
- **Descriptions with multiple codes**: 106
- **Codes with multiple descriptions**: 872

### Employment: consolidated_statistical_area <-> consolidated_statistical_area_code
- Total unique pairs: 552
- **Descriptions with multiple codes**: 121
- **Codes with multiple descriptions**: 182

### Accessions: consolidated_statistical_area <-> consolidated_statistical_area_code
- Total unique pairs: 500
- **Descriptions with multiple codes**: 89
- **Codes with multiple descriptions**: 180

### Separations: consolidated_statistical_area <-> consolidated_statistical_area_code
- Total unique pairs: 501
- **Descriptions with multiple codes**: 88
- **Codes with multiple descriptions**: 177

### Employment: locality_pay_area <-> locality_pay_area_code
- Total unique pairs: 72
- **Codes with multiple descriptions**: 12

### Accessions: locality_pay_area <-> locality_pay_area_code
- Total unique pairs: 80
- **Descriptions with multiple codes**: 1
- **Codes with multiple descriptions**: 19

### Separations: locality_pay_area <-> locality_pay_area_code
- Total unique pairs: 79
- **Descriptions with multiple codes**: 2
- **Codes with multiple descriptions**: 18

### Employment: occupational_series <-> occupational_series_code
- Total unique pairs: 678
- **Descriptions with multiple codes**: 1

### Accessions: occupational_series <-> occupational_series_code
- Total unique pairs: 645
- **Descriptions with multiple codes**: 1
- **Codes with multiple descriptions**: 1

### Separations: occupational_series <-> occupational_series_code
- Total unique pairs: 670
- **Descriptions with multiple codes**: 2
- **Codes with multiple descriptions**: 1

### Employment: occupational_group <-> occupational_group_code
- Total unique pairs: 60

### Accessions: occupational_group <-> occupational_group_code
- Total unique pairs: 61

### Separations: occupational_group <-> occupational_group_code
- Total unique pairs: 61

### Employment: occupational_category <-> occupational_category_code
- Total unique pairs: 8
- **Codes with multiple descriptions**: 1

### Accessions: occupational_category <-> occupational_category_code
- Total unique pairs: 8
- **Codes with multiple descriptions**: 1

### Separations: occupational_category <-> occupational_category_code
- Total unique pairs: 8
- **Codes with multiple descriptions**: 1

### Employment: pay_plan <-> pay_plan_code
- Total unique pairs: 184
- **Descriptions with multiple codes**: 3
- **Codes with multiple descriptions**: 2

### Accessions: pay_plan <-> pay_plan_code
- Total unique pairs: 167
- **Descriptions with multiple codes**: 3
- **Codes with multiple descriptions**: 2

### Separations: pay_plan <-> pay_plan_code
- Total unique pairs: 179
- **Descriptions with multiple codes**: 3
- **Codes with multiple descriptions**: 2

### Employment: step_or_rate_type <-> step_or_rate_type_code
- Total unique pairs: 117
- **Codes with multiple descriptions**: 1

### Accessions: step_or_rate_type <-> step_or_rate_type_code
- Total unique pairs: 84
- **Codes with multiple descriptions**: 1

### Separations: step_or_rate_type <-> step_or_rate_type_code
- Total unique pairs: 95
- **Codes with multiple descriptions**: 1

### Employment: pay_basis <-> pay_basis_code
- Total unique pairs: 9
- **Codes with multiple descriptions**: 1

### Accessions: pay_basis <-> pay_basis_code
- Total unique pairs: 7
- **Codes with multiple descriptions**: 1

### Separations: pay_basis <-> pay_basis_code
- Total unique pairs: 9
- **Codes with multiple descriptions**: 1

### Employment: appointment_type <-> appointment_type_code
- Total unique pairs: 21

### Accessions: appointment_type <-> appointment_type_code
- Total unique pairs: 20

### Separations: appointment_type <-> appointment_type_code
- Total unique pairs: 20

### Employment: tenure <-> tenure_code
- Total unique pairs: 6
- **Codes with multiple descriptions**: 1

### Accessions: tenure <-> tenure_code
- Total unique pairs: 6
- **Codes with multiple descriptions**: 1

### Separations: tenure <-> tenure_code
- Total unique pairs: 6
- **Codes with multiple descriptions**: 1

### Employment: work_schedule <-> work_schedule_code
- Total unique pairs: 12
- **Codes with multiple descriptions**: 1

### Accessions: work_schedule <-> work_schedule_code
- Total unique pairs: 10
- **Codes with multiple descriptions**: 1

### Separations: work_schedule <-> work_schedule_code
- Total unique pairs: 10

### Employment: position_occupied <-> position_occupied_code
- Total unique pairs: 6
- **Codes with multiple descriptions**: 1

### Accessions: position_occupied <-> position_occupied_code
- Total unique pairs: 6
- **Codes with multiple descriptions**: 1

### Separations: position_occupied <-> position_occupied_code
- Total unique pairs: 6
- **Codes with multiple descriptions**: 1

### Employment: supervisory_status <-> supervisory_status_code
- Total unique pairs: 7

### Accessions: supervisory_status <-> supervisory_status_code
- Total unique pairs: 8
- **Codes with multiple descriptions**: 1

### Separations: supervisory_status <-> supervisory_status_code
- Total unique pairs: 8
- **Codes with multiple descriptions**: 1

### Employment: flsa_category <-> flsa_category_code
- Total unique pairs: 3

### Accessions: flsa_category <-> flsa_category_code
- Total unique pairs: 4
- **Codes with multiple descriptions**: 1

### Separations: flsa_category <-> flsa_category_code
- Total unique pairs: 4
- **Codes with multiple descriptions**: 1

### Employment: bargaining_unit <-> bargaining_unit_code
- Total unique pairs: 748
- **Descriptions with multiple codes**: 54
- **Codes with multiple descriptions**: 87

### Accessions: bargaining_unit <-> bargaining_unit_code
- Total unique pairs: 687
- **Descriptions with multiple codes**: 46
- **Codes with multiple descriptions**: 138

### Separations: bargaining_unit <-> bargaining_unit_code
- Total unique pairs: 807
- **Descriptions with multiple codes**: 53
- **Codes with multiple descriptions**: 191

### Employment: education_level <-> education_level_code
- Total unique pairs: 24
- **Codes with multiple descriptions**: 1

### Accessions: education_level <-> education_level_code
- Total unique pairs: 24
- **Codes with multiple descriptions**: 1

### Separations: education_level <-> education_level_code
- Total unique pairs: 24
- **Codes with multiple descriptions**: 1

### Accessions: accession_category <-> accession_category_code
- Total unique pairs: 5

### Separations: separation_category <-> separation_category_code
- Total unique pairs: 9

## Temporal Category Changes

### Employment.agency
- **New categories appeared**: 20
  - CIVIL RIGHTS COLD CASE REVIEW BOARD in 202303
  - COMMISSION ON THE STATE in 202303
  - COUNCIL OF ECONOMIC ADVISERS in 202505
  - COUNCIL OF INSP. GEN. ON INTEG.& EFFIC. in 202212
  - COUNCIL ON ENVIR QUAL/OFC OF ENVIR QUAL in 202505
- **Categories disappeared**: 20
  - COMMISSION ON THE STATE in 202310
  - COUNCIL OF ECONOMIC ADVISERS in 202504
  - COUNCIL OF INSP. GEN. ON INTEG.& EFFIC. in 202210
  - COUNCIL ON ENVIR QUAL/OFC OF ENVIR QUAL in 202504
  - DELTA REGIONAL AUTHORITY in 202207

### Employment.department
- **New categories appeared**: 20
  - CIVIL RIGHTS COLD CASE REVIEW BOARD (CRCCRB) in 202303
  - COMMISSION ON THE STATE OF U.S. OLYMPICS AND PARALYMPICS (CSUSOP) in 202303
  - COUNCIL OF ECONOMIC ADVISERS in 202505
  - COUNCIL OF THE INSPECTORS GENERAL ON INTEGRITY AND EFFICIENCY in 202212
  - COUNCIL ON ENVIRONMENTAL QUALITY/OFFICE OF ENVIRONMENTAL QUALITY in 202505
- **Categories disappeared**: 20
  - COMMISSION ON THE STATE OF U.S. OLYMPICS AND PARALYMPICS (CSUSOP) in 202310
  - COUNCIL OF ECONOMIC ADVISERS in 202504
  - COUNCIL OF THE INSPECTORS GENERAL ON INTEGRITY AND EFFICIENCY in 202210
  - COUNCIL ON ENVIRONMENTAL QUALITY/OFFICE OF ENVIRONMENTAL QUALITY in 202504
  - DELTA REGIONAL AUTHORITY in 202207

### Employment.pay_plan
- **New categories appeared**: 20
  - CONTRACT EDUCATION--SCHOOL YEAR in 202206
  - CONTRACT EDUCATION--SCHOOL YEAR in 202602
  - CONTRACT EDUCATION--YEAR LONG in 202206
  - CONTRACT EDUCATION--YEAR LONG in 202602
  - EMPLOYEES IN NAVAL NUCLEAR PROPULSION PROGRAM PROFESSIONAL, TECHNICAL, AND ADMINISTRATIVE CAREER PATH UNDER in 202303
- **Categories disappeared**: 12
  - CONTRACT EDUCATION--SCHOOL YEAR in 202504
  - CONTRACT EDUCATION--YEAR LONG in 202504
  - EXCEPTED SERVICE POSITIONS DESIGNATED AND PAID RATES OF BASIC PAY UNDER THE DEPARTMENT OF ENERGY'S (DOE) in 202505
  - GS EMPLOYEES IN GRADES 3 THROUGH 10 PAID A LAW ENFORCEMENT OFFICER SPECIAL BASE RATE in 202504
  - NO DATA REPORTED in 202603

### Employment.grade
- **New categories appeared**: 20
  - 19 in 202301
  - 1A in 202411
  - 2A in 202506
  - 32 in 202206
  - 32 in 202306
- **Categories disappeared**: 20
  - 19 in 202208
  - 1A in 202510
  - 2A in 202510
  - 32 in 202209
  - 32 in 202308

### Employment.appointment_type
- **New categories appeared**: 3
  - LIMITED EMERGENCY (SENIOR EXECUTIVE SERVICE NONPERMANENT) in 202503
  - SCHEDULE POLICY/CAREER (EXCEPTED SERVICE NONPERMANENT) in 202606
  - SCHEDULE POLICY/CAREER (EXCEPTED SERVICE PERMANENT) in 202606
- **Categories disappeared**: 1
  - LIMITED EMERGENCY (SENIOR EXECUTIVE SERVICE NONPERMANENT) in 202505

### Employment.work_schedule
- **New categories appeared**: 7
  - BAYLOR PLAN in 202307
  - BAYLOR PLAN in 202309
  - BAYLOR PLAN in 202411
  - BAYLOR PLAN in 202506
  - BAYLOR PLAN in 202603
- **Categories disappeared**: 7
  - BAYLOR PLAN in 202303
  - BAYLOR PLAN in 202308
  - BAYLOR PLAN in 202311
  - BAYLOR PLAN in 202502
  - BAYLOR PLAN in 202508

### Employment.tenure
- **New categories appeared**: 1
  - NO DATA REPORTED in 202504

### Employment.age_bracket
- **New categories appeared**: 4
  - UNSPECIFIED in 202203
  - UNSPECIFIED in 202208
  - UNSPECIFIED in 202301
  - UNSPECIFIED in 202303
- **Categories disappeared**: 4
  - UNSPECIFIED in 202204
  - UNSPECIFIED in 202210
  - UNSPECIFIED in 202302
  - UNSPECIFIED in 202304

### Accessions.agency
- **New categories appeared**: 20
  - ADMIN CONFERENCE OF THE UNITED STATES in 202202
  - ADMIN CONFERENCE OF THE UNITED STATES in 202207
  - ADMIN CONFERENCE OF THE UNITED STATES in 202211
  - ADMIN CONFERENCE OF THE UNITED STATES in 202305
  - ADMIN CONFERENCE OF THE UNITED STATES in 202406
- **Categories disappeared**: 20
  - ADMIN CONFERENCE OF THE UNITED STATES in 202203
  - ADMIN CONFERENCE OF THE UNITED STATES in 202208
  - ADMIN CONFERENCE OF THE UNITED STATES in 202212
  - ADMIN CONFERENCE OF THE UNITED STATES in 202307
  - ADMIN CONFERENCE OF THE UNITED STATES in 202407

### Accessions.department
- **New categories appeared**: 20
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202202
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202207
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202211
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202305
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202406
- **Categories disappeared**: 20
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202203
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202208
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202212
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202307
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202407

### Accessions.pay_plan
- **New categories appeared**: 20
  - ADMINISTRATION SUPPORT in 202508
  - ADMINISTRATION SUPPORT in 202512
  - ADMINISTRATIVE in 202504
  - ADMINISTRATIVE in 202506
  - ADMINISTRATIVE in 202509
- **Categories disappeared**: 20
  - ADMINISTRATION SUPPORT in 202506
  - ADMINISTRATION SUPPORT in 202510
  - ADMINISTRATIVE in 202502
  - ADMINISTRATIVE in 202505
  - ADMINISTRATIVE in 202507

### Accessions.grade
- **New categories appeared**: 20
  - 16 in 202406
  - 16 in 202507
  - 17 in 202204
  - 17 in 202208
  - 17 in 202304
- **Categories disappeared**: 20
  - 16 in 202405
  - 16 in 202504
  - 17 in 202203
  - 17 in 202206
  - 17 in 202301

### Accessions.appointment_type
- **New categories appeared**: 20
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202211
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202305
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202312
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202501
  - LIMITED EMERGENCY (SENIOR EXECUTIVE SERVICE NONPERMANENT) in 202209
- **Categories disappeared**: 20
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202304
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202311
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202401
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202502
  - LIMITED EMERGENCY (SENIOR EXECUTIVE SERVICE NONPERMANENT) in 202210

### Accessions.work_schedule
- **New categories appeared**: 17
  - BAYLOR PLAN in 202206
  - BAYLOR PLAN in 202407
  - NO DATA REPORTED in 202608
  - NULL in 202211
  - NULL in 202301
- **Categories disappeared**: 17
  - BAYLOR PLAN in 202207
  - BAYLOR PLAN in 202408
  - NULL in 202212
  - NULL in 202302
  - NULL in 202307

### Accessions.occupational_category
- **New categories appeared**: 1
  - NO DATA REPORTED in 202608

### Accessions.tenure
- **New categories appeared**: 1
  - NO DATA REPORTED in 202608

### Accessions.accession_category
- **New categories appeared**: 9
  - TRANSFER IN - MASS TRANSFER in 202205
  - TRANSFER IN - MASS TRANSFER in 202207
  - TRANSFER IN - MASS TRANSFER in 202301
  - TRANSFER IN - MASS TRANSFER in 202307
  - TRANSFER IN - MASS TRANSFER in 202310
- **Categories disappeared**: 9
  - TRANSFER IN - MASS TRANSFER in 202206
  - TRANSFER IN - MASS TRANSFER in 202212
  - TRANSFER IN - MASS TRANSFER in 202305
  - TRANSFER IN - MASS TRANSFER in 202308
  - TRANSFER IN - MASS TRANSFER in 202311

### Separations.agency
- **New categories appeared**: 20
  - ADMIN CONFERENCE OF THE UNITED STATES in 202206
  - ADMIN CONFERENCE OF THE UNITED STATES in 202211
  - ADMIN CONFERENCE OF THE UNITED STATES in 202306
  - ADMIN CONFERENCE OF THE UNITED STATES in 202408
  - ADMIN CONFERENCE OF THE UNITED STATES in 202412
- **Categories disappeared**: 20
  - ADMIN CONFERENCE OF THE UNITED STATES in 202210
  - ADMIN CONFERENCE OF THE UNITED STATES in 202212
  - ADMIN CONFERENCE OF THE UNITED STATES in 202307
  - ADMIN CONFERENCE OF THE UNITED STATES in 202409
  - ADMIN CONFERENCE OF THE UNITED STATES in 202502

### Separations.department
- **New categories appeared**: 20
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202206
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202211
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202306
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202408
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202412
- **Categories disappeared**: 20
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202210
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202212
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202307
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202409
  - ADMINISTRATIVE CONFERENCE OF THE UNITED STATES in 202502

### Separations.pay_plan
- **New categories appeared**: 20
  - ADMINISTRATIVE APPEALS JUDGES in 202206
  - ADMINISTRATIVE APPEALS JUDGES in 202212
  - ADMINISTRATIVE APPEALS JUDGES in 202303
  - ADMINISTRATIVE APPEALS JUDGES in 202306
  - ADMINISTRATIVE APPEALS JUDGES in 202312
- **Categories disappeared**: 20
  - ADMINISTRATIVE APPEALS JUDGES in 202207
  - ADMINISTRATIVE APPEALS JUDGES in 202301
  - ADMINISTRATIVE APPEALS JUDGES in 202304
  - ADMINISTRATIVE APPEALS JUDGES in 202309
  - ADMINISTRATIVE APPEALS JUDGES in 202401

### Separations.grade
- **New categories appeared**: 20
  - 18 in 202206
  - 18 in 202210
  - 18 in 202212
  - 18 in 202309
  - 18 in 202311
- **Categories disappeared**: 20
  - 18 in 202204
  - 18 in 202208
  - 18 in 202211
  - 18 in 202308
  - 18 in 202310

### Separations.appointment_type
- **New categories appeared**: 20
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202202
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202207
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202304
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202306
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202310
- **Categories disappeared**: 20
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202203
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202208
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202305
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202307
  - EXECUTIVE (EXCEPTED SERVICE PERMANENT) in 202312

### Separations.work_schedule
- **New categories appeared**: 9
  - BAYLOR PLAN in 202207
  - BAYLOR PLAN in 202210
  - NO DATA REPORTED in 202206
  - NO DATA REPORTED in 202209
  - NO DATA REPORTED in 202302
- **Categories disappeared**: 9
  - BAYLOR PLAN in 202208
  - BAYLOR PLAN in 202211
  - NO DATA REPORTED in 202205
  - NO DATA REPORTED in 202208
  - NO DATA REPORTED in 202301

### Separations.occupational_category
- **New categories appeared**: 8
  - NO DATA REPORTED in 202206
  - NO DATA REPORTED in 202210
  - NO DATA REPORTED in 202302
  - NO DATA REPORTED in 202312
  - NO DATA REPORTED in 202406
- **Categories disappeared**: 9
  - NO DATA REPORTED in 202205
  - NO DATA REPORTED in 202208
  - NO DATA REPORTED in 202301
  - NO DATA REPORTED in 202311
  - NO DATA REPORTED in 202401

### Separations.tenure
- **New categories appeared**: 10
  - NO DATA REPORTED in 202407
  - NO DATA REPORTED in 202409
  - NO DATA REPORTED in 202608
  - NULL in 202210
  - NULL in 202312
- **Categories disappeared**: 10
  - NO DATA REPORTED in 202408
  - NO DATA REPORTED in 202410
  - NULL in 202209
  - NULL in 202310
  - NULL in 202401

### Separations.age_bracket
- **New categories appeared**: 1
  - UNSPECIFIED in 202606
- **Categories disappeared**: 1
  - UNSPECIFIED in 202607

### Separations.separation_category
- **New categories appeared**: 4
  - REDUCTION IN FORCE (RIF) in 202206
  - REDUCTION IN FORCE (RIF) in 202209
  - REDUCTION IN FORCE (RIF) in 202309
  - REDUCTION IN FORCE (RIF) in 202404
- **Categories disappeared**: 4
  - REDUCTION IN FORCE (RIF) in 202205
  - REDUCTION IN FORCE (RIF) in 202208
  - REDUCTION IN FORCE (RIF) in 202308
  - REDUCTION IN FORCE (RIF) in 202401

## Cross-Dataset Category Comparison

### age_bracket
- Datasets: Employment, Accessions, Separations
- Total unique categories: 12
  - **65 OR MORE**: Employment=5.5%, Accessions=2.5%, Separations=12.6%
  - **20-24**: Employment=2.3%, Accessions=13.5%, Separations=6.4%
  - **60-64**: Employment=9.5%, Accessions=3.4%, Separations=13.9%

### agency
- Datasets: Employment, Accessions, Separations
- Total unique categories: 136

### agency_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 134

### agency_subelement
- Datasets: Employment, Accessions, Separations
- Total unique categories: 556

### agency_subelement_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 574

### appointment_type
- Datasets: Employment, Accessions, Separations
- Total unique categories: 20
  - **CAREER-CONDITIONAL (COMPETITIVE SERVICE PERMANENT)**: Employment=12.3%, Accessions=38.3%, Separations=15.0%
  - **CAREER (COMPETITIVE SERVICE PERMANENT)**: Employment=53.8%, Accessions=9.0%, Separations=42.3%

### appointment_type_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 20
  - **15**: Employment=12.3%, Accessions=38.3%, Separations=15.0%
  - **10**: Employment=53.8%, Accessions=9.0%, Separations=42.3%

### bargaining_unit
- Datasets: Employment, Accessions, Separations
- Total unique categories: 832

### bargaining_unit_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 659

### bargaining_unit_status
- Datasets: Employment, Accessions, Separations
- Total unique categories: 4

### cfo_act_agency_indicator
- Datasets: Employment, Accessions, Separations
- Total unique categories: 2

### consolidated_statistical_area
- Datasets: Employment, Accessions, Separations
- Total unique categories: 358

### consolidated_statistical_area_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 207

### core_based_statistical_area
- Datasets: Employment, Accessions, Separations
- Total unique categories: 1853

### core_based_statistical_area_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 1008

### department
- Datasets: Employment, Accessions, Separations
- Total unique categories: 133

### department_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 133

### duty_station_city
- Datasets: Employment, Accessions, Separations
- Total unique categories: 13080

### duty_station_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 20701

### duty_station_country
- Datasets: Employment, Accessions, Separations
- Total unique categories: 172

### duty_station_country_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 171

### duty_station_county
- Datasets: Employment, Accessions, Separations
- Total unique categories: 1823

### duty_station_county_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 327

### duty_station_state
- Datasets: Employment, Accessions, Separations
- Total unique categories: 52

### duty_station_state_abbreviation
- Datasets: Employment, Accessions, Separations
- Total unique categories: 52

### duty_station_state_country_territory_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 227

### education_level
- Datasets: Employment, Accessions, Separations
- Total unique categories: 23
  - **HIGH SCHOOL GRADUATE OR CERTIFICATE OF EQUIVALENCY**: Employment=26.8%, Accessions=38.6%, Separations=31.9%

### education_level_bracket
- Datasets: Employment, Accessions, Separations
- Total unique categories: 6
  - **HIGH SCHOOL OR LESS**: Employment=28.6%, Accessions=40.0%, Separations=33.7%

### education_level_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 22
  - **04**: Employment=26.8%, Accessions=38.6%, Separations=31.9%

### flsa_category
- Datasets: Employment, Accessions, Separations
- Total unique categories: 3
  - **NONEXEMPT EMPLOYEE**: Employment=43.0%, Accessions=59.5%, Separations=49.5%
  - **EXEMPT EMPLOYEE**: Employment=57.0%, Accessions=40.4%, Separations=50.4%

### flsa_category_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 2
  - **E**: Employment=57.0%, Accessions=40.4%, Separations=50.4%
  - **N**: Employment=43.0%, Accessions=59.5%, Separations=49.5%

### grade
- Datasets: Employment, Accessions, Separations
- Total unique categories: 232

### locality_pay_area
- Datasets: Employment, Accessions, Separations
- Total unique categories: 73

### locality_pay_area_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 59

### nsftp_indicator
- Datasets: Employment, Accessions, Separations
- Total unique categories: 2
  - **Y**: Employment=90.8%, Accessions=67.3%, Separations=73.5%
  - **N**: Employment=9.2%, Accessions=32.7%, Separations=26.5%

### occupational_category
- Datasets: Employment, Accessions, Separations
- Total unique categories: 7
  - **PROFESSIONAL**: Employment=28.3%, Accessions=23.8%, Separations=13.1%
  - **ADMINISTRATIVE**: Employment=39.1%, Accessions=27.3%, Separations=18.5%
  - **NO DATA REPORTED**: Employment=0.0%, Accessions=0.0%, Separations=30.7%

### occupational_category_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 6
  - **P**: Employment=28.3%, Accessions=23.8%, Separations=13.1%
  - **A**: Employment=39.1%, Accessions=27.3%, Separations=18.5%

### occupational_group
- Datasets: Employment, Accessions, Separations
- Total unique categories: 60

### occupational_group_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 60

### occupational_series
- Datasets: Employment, Accessions, Separations
- Total unique categories: 677

### occupational_series_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 680

### pay_basis
- Datasets: Employment, Accessions, Separations
- Total unique categories: 8

### pay_basis_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 7

### pay_plan
- Datasets: Employment, Accessions, Separations
- Total unique categories: 182

### pay_plan_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 183

### personnel_office_identifier_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 880

### position_occupied
- Datasets: Employment, Accessions, Separations
- Total unique categories: 5

### position_occupied_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 4

### source_file
- Datasets: Employment, Accessions, Separations
- Total unique categories: 168

### stem_occupation
- Datasets: Employment, Accessions, Separations
- Total unique categories: 4

### stem_occupation_type
- Datasets: Employment, Accessions, Separations
- Total unique categories: 7

### step_or_rate_type
- Datasets: Employment, Accessions, Separations
- Total unique categories: 116
  - **RATE 01**: Employment=12.4%, Accessions=56.7%, Separations=21.4%

### step_or_rate_type_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 115
  - **01**: Employment=12.4%, Accessions=56.7%, Separations=21.4%

### supervisory_status
- Datasets: Employment, Accessions, Separations
- Total unique categories: 7
  - **ALL OTHER POSITIONS**: Employment=83.9%, Accessions=95.6%, Separations=87.0%

### supervisory_status_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 6
  - **8**: Employment=83.9%, Accessions=95.6%, Separations=87.0%

### tenure
- Datasets: Employment, Accessions, Separations
- Total unique categories: 5
  - **NO TENURE GROUP - EMPLOYEES (E.G., TEMPORARIES OR SES) NOT IN TENURE GROUPS 1, 2, OR 3 FOR RIF PURPOSES**: Employment=2.9%, Accessions=17.7%, Separations=14.2%
  - **TENURE GROUP 2 - CAREER-CONDITIONAL OR OTHER APPT THAT IS CONDITIONAL OR REQUIRES PROBATIONARY OR TRIAL PERIOD**: Employment=16.5%, Accessions=57.7%, Separations=20.7%
  - **TENURE GROUP 1 - CAREER OR SERVING AN APPOINTMENT CARRYING NO RESTRICTION OR CONDITION**: Employment=77.0%, Accessions=15.5%, Separations=58.2%

### tenure_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 4
  - **0**: Employment=2.9%, Accessions=17.7%, Separations=14.2%
  - **1**: Employment=77.0%, Accessions=15.5%, Separations=58.2%
  - **2**: Employment=16.5%, Accessions=57.7%, Separations=20.7%

### veteran_indicator
- Datasets: Employment, Accessions, Separations
- Total unique categories: 2

### work_schedule
- Datasets: Employment, Accessions, Separations
- Total unique categories: 11

### work_schedule_code
- Datasets: Employment, Accessions, Separations
- Total unique categories: 10