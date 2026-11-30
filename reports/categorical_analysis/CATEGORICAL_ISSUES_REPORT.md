# Categorical Data Quality Issues & Anomalies Report

Generated: 2026-11-28 23:24:26

*Note: Analysis based on FULL dataset (all 168 files processed locally).*

## Legend
- **CONFIRMED**: Verified against official OPM documentation
- **SUSPECTED**: Pattern anomaly requiring investigation
- **EXPECTED**: Known limitation per OPM guidance (e.g., expected missingness)

## Invalid Values (CONFIRMED - Violate OPM Domains)

### Employment.age_bracket
- **40-44**: Not in official OPM value domain
- **50-54**: Not in official OPM value domain
- **45-49**: Not in official OPM value domain
- **55-59**: Not in official OPM value domain
- **35-39**: Not in official OPM value domain
- **60-64**: Not in official OPM value domain
- **30-34**: Not in official OPM value domain
- **25-29**: Not in official OPM value domain
- **65 OR MORE**: Not in official OPM value domain
- **20-24**: Not in official OPM value domain
- **LESS THAN 20**: Not in official OPM value domain
- **UNSPECIFIED**: Not in official OPM value domain

### Employment.bargaining_unit_status
- **ELIGIBLE_IN_BU**: Not in official OPM value domain
- **NOT_ELIGIBLE**: Not in official OPM value domain
- **ELIGIBLE_NOT_IN_BU**: Not in official OPM value domain
- **UNKNOWN**: Not in official OPM value domain

### Employment.cfo_act_agency_indicator
- **CFO ACT AGENCY**: Not in official OPM value domain
- **OTHER AGENCY**: Not in official OPM value domain

### Employment.education_level_bracket
- **HIGH SCHOOL OR LESS**: Not in official OPM value domain
- **BACHELORS DEGREE**: Not in official OPM value domain
- **MASTERS OR PROFESSIONAL DEGREE**: Not in official OPM value domain
- **SOME COLLEGE OR ASSOCIATES DEGREE**: Not in official OPM value domain
- **DOCTORATE DEGREE**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Employment.flsa_category
- **EXEMPT EMPLOYEE**: Not in official OPM value domain
- **NONEXEMPT EMPLOYEE**: Not in official OPM value domain

### Employment.occupational_category
- **ADMINISTRATIVE**: Not in official OPM value domain
- **PROFESSIONAL**: Not in official OPM value domain
- **TECHNICAL**: Not in official OPM value domain
- **BLUE COLLAR**: Not in official OPM value domain
- **CLERICAL**: Not in official OPM value domain
- **OTHER WHITE COLLAR**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Employment.occupational_category_code
- **B**: Not in official OPM value domain

### Employment.pay_basis
- **PER ANNUM**: Not in official OPM value domain
- **PER HOUR**: Not in official OPM value domain
- **SCHOOL YEAR**: Not in official OPM value domain
- **PER DIEM**: Not in official OPM value domain
- **WITHOUT COMPENSATION**: Not in official OPM value domain
- **PIECE WORK**: Not in official OPM value domain
- **FEE BASIS**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Employment.pay_basis_code
- **SY**: Not in official OPM value domain
- **WC**: Not in official OPM value domain
- **FB**: Not in official OPM value domain

### Employment.position_occupied
- **COMPETITIVE SERVICE**: Not in official OPM value domain
- **EXCEPTED SERVICE**: Not in official OPM value domain
- **SES CAREER RESERVED**: Not in official OPM value domain
- **SES GENERAL**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Employment.stem_occupation
- **ALL OTHER OCCUPATIONS**: Not in official OPM value domain
- **STEM OCCUPATIONS**: Not in official OPM value domain
- **HEALTH OCCUPATIONS**: Not in official OPM value domain
- **UNSPECIFIED**: Not in official OPM value domain

### Employment.stem_occupation_type
- **ALL OTHER OCCUPATIONS**: Not in official OPM value domain
- **HEALTH OCCUPATIONS**: Not in official OPM value domain
- **SCIENCE OCCUPATIONS**: Not in official OPM value domain
- **ENGINEERING OCCUPATIONS**: Not in official OPM value domain
- **TECHNOLOGY OCCUPATIONS**: Not in official OPM value domain
- **MATHEMATICS OCCUPATIONS**: Not in official OPM value domain
- **UNSPECIFIED**: Not in official OPM value domain

### Employment.supervisory_status
- **ALL OTHER POSITIONS**: Not in official OPM value domain
- **SUPERVISOR OR MANAGER**: Not in official OPM value domain
- **SUPERVISOR (CSRA)**: Not in official OPM value domain
- **LEADER**: Not in official OPM value domain
- **TEAM LEADER**: Not in official OPM value domain
- **MANAGEMENT OFFICIAL (CSRA)**: Not in official OPM value domain

### Employment.supervisory_status_code
- **8**: Not in official OPM value domain
- **6**: Not in official OPM value domain
- **7**: Not in official OPM value domain

### Employment.tenure
- **TENURE GROUP 1 - CAREER OR SERVING AN APPOINTMENT CARRYING NO RESTRICTION OR CONDITION**: Not in official OPM value domain
- **TENURE GROUP 2 - CAREER-CONDITIONAL OR OTHER APPT THAT IS CONDITIONAL OR REQUIRES PROBATIONARY OR TRIAL PERIOD**: Not in official OPM value domain
- **TENURE GROUP 3 - TAPER/TERM OR PROVISIONAL OR APPTS W/OUT TIME LIMIT BUT NOT ACTUALLY OR POTENTIALLY PERMANENT**: Not in official OPM value domain
- **NO TENURE GROUP - EMPLOYEES (E.G., TEMPORARIES OR SES) NOT IN TENURE GROUPS 1, 2, OR 3 FOR RIF PURPOSES**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Employment.tenure_code
- **0**: Not in official OPM value domain

### Employment.work_schedule
- **FULL-TIME**: Not in official OPM value domain
- **PART-TIME**: Not in official OPM value domain
- **INTERMITTENT**: Not in official OPM value domain
- **FULL-TIME SEASONAL**: Not in official OPM value domain
- **INTERMITTENT SEASONAL**: Not in official OPM value domain
- **PART-TIME SEASONAL**: Not in official OPM value domain
- **PART-TIME JOB SHARER**: Not in official OPM value domain
- **PHASED EMPLOYMENT/PHASED RETIREMENT**: Not in official OPM value domain
- **BAYLOR PLAN**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain
- **PART-TIME SEASONAL JOB SHARER**: Not in official OPM value domain

### Employment.work_schedule_code
- **G**: Not in official OPM value domain
- **J**: Not in official OPM value domain
- **Q**: Not in official OPM value domain
- **R**: Not in official OPM value domain
- **B**: Not in official OPM value domain
- **T**: Not in official OPM value domain

### Accessions.age_bracket
- **25-29**: Not in official OPM value domain
- **30-34**: Not in official OPM value domain
- **20-24**: Not in official OPM value domain
- **35-39**: Not in official OPM value domain
- **40-44**: Not in official OPM value domain
- **45-49**: Not in official OPM value domain
- **50-54**: Not in official OPM value domain
- **55-59**: Not in official OPM value domain
- **60-64**: Not in official OPM value domain
- **65 OR MORE**: Not in official OPM value domain
- **LESS THAN 20**: Not in official OPM value domain

### Accessions.bargaining_unit_status
- **ELIGIBLE_IN_BU**: Not in official OPM value domain
- **ELIGIBLE_NOT_IN_BU**: Not in official OPM value domain
- **NOT_ELIGIBLE**: Not in official OPM value domain
- **UNKNOWN**: Not in official OPM value domain

### Accessions.cfo_act_agency_indicator
- **CFO ACT AGENCY**: Not in official OPM value domain
- **OTHER AGENCY**: Not in official OPM value domain

### Accessions.education_level_bracket
- **HIGH SCHOOL OR LESS**: Not in official OPM value domain
- **BACHELORS DEGREE**: Not in official OPM value domain
- **MASTERS OR PROFESSIONAL DEGREE**: Not in official OPM value domain
- **SOME COLLEGE OR ASSOCIATES DEGREE**: Not in official OPM value domain
- **DOCTORATE DEGREE**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Accessions.flsa_category
- **NONEXEMPT EMPLOYEE**: Not in official OPM value domain
- **EXEMPT EMPLOYEE**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Accessions.occupational_category
- **ADMINISTRATIVE**: Not in official OPM value domain
- **PROFESSIONAL**: Not in official OPM value domain
- **TECHNICAL**: Not in official OPM value domain
- **CLERICAL**: Not in official OPM value domain
- **BLUE COLLAR**: Not in official OPM value domain
- **OTHER WHITE COLLAR**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Accessions.occupational_category_code
- **B**: Not in official OPM value domain

### Accessions.pathways_group
- **INTERN**: Not in official OPM value domain
- **STUDENT TRAINEE**: Not in official OPM value domain
- **RECENT GRAD**: Not in official OPM value domain
- **PMF**: Not in official OPM value domain

### Accessions.pay_basis
- **PER ANNUM**: Not in official OPM value domain
- **PER HOUR**: Not in official OPM value domain
- **PER DIEM**: Not in official OPM value domain
- **SCHOOL YEAR**: Not in official OPM value domain
- **WITHOUT COMPENSATION**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Accessions.pay_basis_code
- **SY**: Not in official OPM value domain
- **WC**: Not in official OPM value domain

### Accessions.position_occupied
- **COMPETITIVE SERVICE**: Not in official OPM value domain
- **EXCEPTED SERVICE**: Not in official OPM value domain
- **SES GENERAL**: Not in official OPM value domain
- **SES CAREER RESERVED**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Accessions.stem_occupation
- **ALL OTHER OCCUPATIONS**: Not in official OPM value domain
- **STEM OCCUPATIONS**: Not in official OPM value domain
- **HEALTH OCCUPATIONS**: Not in official OPM value domain
- **UNSPECIFIED**: Not in official OPM value domain

### Accessions.stem_occupation_type
- **ALL OTHER OCCUPATIONS**: Not in official OPM value domain
- **HEALTH OCCUPATIONS**: Not in official OPM value domain
- **SCIENCE OCCUPATIONS**: Not in official OPM value domain
- **TECHNOLOGY OCCUPATIONS**: Not in official OPM value domain
- **ENGINEERING OCCUPATIONS**: Not in official OPM value domain
- **MATHEMATICS OCCUPATIONS**: Not in official OPM value domain
- **UNSPECIFIED**: Not in official OPM value domain

### Accessions.supervisory_status
- **ALL OTHER POSITIONS**: Not in official OPM value domain
- **SUPERVISOR OR MANAGER**: Not in official OPM value domain
- **SUPERVISOR (CSRA)**: Not in official OPM value domain
- **MANAGEMENT OFFICIAL (CSRA)**: Not in official OPM value domain
- **LEADER**: Not in official OPM value domain
- **TEAM LEADER**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Accessions.supervisory_status_code
- **8**: Not in official OPM value domain
- **6**: Not in official OPM value domain
- **7**: Not in official OPM value domain

### Accessions.tenure
- **TENURE GROUP 2 - CAREER-CONDITIONAL OR OTHER APPT THAT IS CONDITIONAL OR REQUIRES PROBATIONARY OR TRIAL PERIOD**: Not in official OPM value domain
- **NO TENURE GROUP - EMPLOYEES (E.G., TEMPORARIES OR SES) NOT IN TENURE GROUPS 1, 2, OR 3 FOR RIF PURPOSES**: Not in official OPM value domain
- **TENURE GROUP 1 - CAREER OR SERVING AN APPOINTMENT CARRYING NO RESTRICTION OR CONDITION**: Not in official OPM value domain
- **TENURE GROUP 3 - TAPER/TERM OR PROVISIONAL OR APPTS W/OUT TIME LIMIT BUT NOT ACTUALLY OR POTENTIALLY PERMANENT**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Accessions.tenure_code
- **0**: Not in official OPM value domain

### Accessions.work_schedule
- **FULL-TIME**: Not in official OPM value domain
- **INTERMITTENT**: Not in official OPM value domain
- **FULL-TIME SEASONAL**: Not in official OPM value domain
- **PART-TIME**: Not in official OPM value domain
- **INTERMITTENT SEASONAL**: Not in official OPM value domain
- **PART-TIME SEASONAL**: Not in official OPM value domain
- **PART-TIME JOB SHARER**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain
- **BAYLOR PLAN**: Not in official OPM value domain

### Accessions.work_schedule_code
- **G**: Not in official OPM value domain
- **J**: Not in official OPM value domain
- **Q**: Not in official OPM value domain
- **B**: Not in official OPM value domain

### Separations.age_bracket
- **60-64**: Not in official OPM value domain
- **65 OR MORE**: Not in official OPM value domain
- **55-59**: Not in official OPM value domain
- **35-39**: Not in official OPM value domain
- **30-34**: Not in official OPM value domain
- **25-29**: Not in official OPM value domain
- **40-44**: Not in official OPM value domain
- **50-54**: Not in official OPM value domain
- **45-49**: Not in official OPM value domain
- **20-24**: Not in official OPM value domain
- **LESS THAN 20**: Not in official OPM value domain
- **UNSPECIFIED**: Not in official OPM value domain

### Separations.bargaining_unit_status
- **ELIGIBLE_IN_BU**: Not in official OPM value domain
- **NOT_ELIGIBLE**: Not in official OPM value domain
- **ELIGIBLE_NOT_IN_BU**: Not in official OPM value domain
- **UNKNOWN**: Not in official OPM value domain

### Separations.cfo_act_agency_indicator
- **CFO ACT AGENCY**: Not in official OPM value domain
- **OTHER AGENCY**: Not in official OPM value domain

### Separations.education_level_bracket
- **HIGH SCHOOL OR LESS**: Not in official OPM value domain
- **BACHELORS DEGREE**: Not in official OPM value domain
- **MASTERS OR PROFESSIONAL DEGREE**: Not in official OPM value domain
- **SOME COLLEGE OR ASSOCIATES DEGREE**: Not in official OPM value domain
- **DOCTORATE DEGREE**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Separations.flsa_category
- **EXEMPT EMPLOYEE**: Not in official OPM value domain
- **NONEXEMPT EMPLOYEE**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Separations.occupational_category
- **NO DATA REPORTED**: Not in official OPM value domain
- **ADMINISTRATIVE**: Not in official OPM value domain
- **PROFESSIONAL**: Not in official OPM value domain
- **TECHNICAL**: Not in official OPM value domain
- **BLUE COLLAR**: Not in official OPM value domain
- **CLERICAL**: Not in official OPM value domain
- **OTHER WHITE COLLAR**: Not in official OPM value domain

### Separations.occupational_category_code
- **B**: Not in official OPM value domain

### Separations.pay_basis
- **PER ANNUM**: Not in official OPM value domain
- **PER HOUR**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain
- **PER DIEM**: Not in official OPM value domain
- **SCHOOL YEAR**: Not in official OPM value domain
- **WITHOUT COMPENSATION**: Not in official OPM value domain
- **FEE BASIS**: Not in official OPM value domain
- **PIECE WORK**: Not in official OPM value domain

### Separations.pay_basis_code
- **SY**: Not in official OPM value domain
- **WC**: Not in official OPM value domain
- **FB**: Not in official OPM value domain

### Separations.position_occupied
- **COMPETITIVE SERVICE**: Not in official OPM value domain
- **EXCEPTED SERVICE**: Not in official OPM value domain
- **SES GENERAL**: Not in official OPM value domain
- **SES CAREER RESERVED**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Separations.stem_occupation
- **ALL OTHER OCCUPATIONS**: Not in official OPM value domain
- **STEM OCCUPATIONS**: Not in official OPM value domain
- **HEALTH OCCUPATIONS**: Not in official OPM value domain
- **UNSPECIFIED**: Not in official OPM value domain

### Separations.stem_occupation_type
- **ALL OTHER OCCUPATIONS**: Not in official OPM value domain
- **HEALTH OCCUPATIONS**: Not in official OPM value domain
- **SCIENCE OCCUPATIONS**: Not in official OPM value domain
- **TECHNOLOGY OCCUPATIONS**: Not in official OPM value domain
- **ENGINEERING OCCUPATIONS**: Not in official OPM value domain
- **MATHEMATICS OCCUPATIONS**: Not in official OPM value domain
- **UNSPECIFIED**: Not in official OPM value domain

### Separations.supervisory_status
- **ALL OTHER POSITIONS**: Not in official OPM value domain
- **SUPERVISOR OR MANAGER**: Not in official OPM value domain
- **SUPERVISOR (CSRA)**: Not in official OPM value domain
- **LEADER**: Not in official OPM value domain
- **MANAGEMENT OFFICIAL (CSRA)**: Not in official OPM value domain
- **TEAM LEADER**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Separations.supervisory_status_code
- **8**: Not in official OPM value domain
- **6**: Not in official OPM value domain
- **7**: Not in official OPM value domain

### Separations.tenure
- **TENURE GROUP 1 - CAREER OR SERVING AN APPOINTMENT CARRYING NO RESTRICTION OR CONDITION**: Not in official OPM value domain
- **TENURE GROUP 2 - CAREER-CONDITIONAL OR OTHER APPT THAT IS CONDITIONAL OR REQUIRES PROBATIONARY OR TRIAL PERIOD**: Not in official OPM value domain
- **NO TENURE GROUP - EMPLOYEES (E.G., TEMPORARIES OR SES) NOT IN TENURE GROUPS 1, 2, OR 3 FOR RIF PURPOSES**: Not in official OPM value domain
- **TENURE GROUP 3 - TAPER/TERM OR PROVISIONAL OR APPTS W/OUT TIME LIMIT BUT NOT ACTUALLY OR POTENTIALLY PERMANENT**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain

### Separations.tenure_code
- **0**: Not in official OPM value domain

### Separations.work_schedule
- **FULL-TIME**: Not in official OPM value domain
- **INTERMITTENT**: Not in official OPM value domain
- **PART-TIME**: Not in official OPM value domain
- **FULL-TIME SEASONAL**: Not in official OPM value domain
- **NO DATA REPORTED**: Not in official OPM value domain
- **INTERMITTENT SEASONAL**: Not in official OPM value domain
- **PART-TIME SEASONAL**: Not in official OPM value domain
- **PHASED EMPLOYMENT/PHASED RETIREMENT**: Not in official OPM value domain
- **PART-TIME JOB SHARER**: Not in official OPM value domain
- **BAYLOR PLAN**: Not in official OPM value domain

### Separations.work_schedule_code
- **G**: Not in official OPM value domain
- **J**: Not in official OPM value domain
- **Q**: Not in official OPM value domain
- **R**: Not in official OPM value domain
- **B**: Not in official OPM value domain

## Code/Description Mismatches (SUSPECTED)
- **Codes mapped to multiple descriptions**: 2
  - 'LP': 2 different descriptions
  - 'DO': 2 different descriptions
- **Codes mapped to multiple descriptions**: 2
  - 'LP': 2 different descriptions
  - 'DO': 2 different descriptions
- **Codes mapped to multiple descriptions**: 2
  - 'LP': 2 different descriptions
  - 'DO': 2 different descriptions

### Employment: agency_subelement <-> agency_subelement_code
- **Descriptions mapped to multiple codes**: 11
  - 'OFFICE OF INSPECTOR GENERAL': 8 different codes
  - 'NULL': 8 different codes
  - 'OFFICE OF THE INSPECTOR GENERAL': 7 different codes
  - 'OFFICE OF THE CHIEF FINANCIAL OFFICER': 4 different codes
  - 'OFFICE OF THE CHIEF INFORMATION OFFICER': 3 different codes
- **Codes mapped to multiple descriptions**: 12
  - 'ARXT': 2 different descriptions
  - 'DD16': 2 different descriptions
  - 'NV52': 2 different descriptions
  - 'NV15': 2 different descriptions
  - 'IN26': 2 different descriptions

### Accessions: agency_subelement <-> agency_subelement_code
- **Descriptions mapped to multiple codes**: 11
  - 'OFFICE OF INSPECTOR GENERAL': 8 different codes
  - 'OFFICE OF THE INSPECTOR GENERAL': 7 different codes
  - 'NULL': 5 different codes
  - 'OFFICE OF THE CHIEF FINANCIAL OFFICER': 4 different codes
  - 'OFFICE OF THE CHIEF INFORMATION OFFICER': 3 different codes
- **Codes mapped to multiple descriptions**: 12
  - 'DJ07': 2 different descriptions
  - 'DD16': 2 different descriptions
  - 'ARXT': 2 different descriptions
  - 'LP00': 2 different descriptions
  - 'NV52': 2 different descriptions

### Separations: agency_subelement <-> agency_subelement_code
- **Descriptions mapped to multiple codes**: 12
  - 'OFFICE OF INSPECTOR GENERAL': 8 different codes
  - 'OFFICE OF THE INSPECTOR GENERAL': 7 different codes
  - 'NULL': 7 different codes
  - 'OFFICE OF THE CHIEF FINANCIAL OFFICER': 4 different codes
  - 'OFFICE OF THE CHIEF INFORMATION OFFICER': 3 different codes
- **Codes mapped to multiple descriptions**: 14
  - 'NV52': 2 different descriptions
  - 'IN27': 2 different descriptions
  - 'FRFT': 2 different descriptions
  - 'DD16': 2 different descriptions
  - 'ARXT': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'LP': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'LP': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'LP': 2 different descriptions

### Employment: duty_station_city <-> duty_station_code
- **Descriptions mapped to multiple codes**: 2674
  - 'NULL': 1036 different codes
  - 'CLINTON': 26 different codes
  - 'MADISON': 24 different codes
  - 'FRANKLIN': 24 different codes
  - 'GREENVILLE': 21 different codes
- **Codes mapped to multiple descriptions**: 10
  - '364170081': 2 different descriptions
  - '471260179': 2 different descriptions
  - '410130001': 2 different descriptions
  - '040128001': 2 different descriptions
  - '090369110': 2 different descriptions

### Accessions: duty_station_city <-> duty_station_code
- **Descriptions mapped to multiple codes**: 1596
  - 'NULL': 448 different codes
  - 'CLINTON': 21 different codes
  - 'FRANKLIN': 18 different codes
  - 'SALEM': 17 different codes
  - 'MADISON': 16 different codes
- **Codes mapped to multiple descriptions**: 7
  - 'NULL': 2 different descriptions
  - '364170081': 2 different descriptions
  - '481195439': 2 different descriptions
  - '040128001': 2 different descriptions
  - '410130001': 2 different descriptions

### Separations: duty_station_city <-> duty_station_code
- **Descriptions mapped to multiple codes**: 1897
  - 'NULL': 605 different codes
  - 'CLINTON': 21 different codes
  - 'MADISON': 19 different codes
  - 'MILFORD': 18 different codes
  - 'WASHINGTON': 17 different codes
- **Codes mapped to multiple descriptions**: 56
  - 'NULL': 2 different descriptions
  - '090280003': 2 different descriptions
  - '090170001': 2 different descriptions
  - '481195439': 2 different descriptions
  - '090825009': 2 different descriptions

### Employment: duty_station_county <-> duty_station_county_code
- **Descriptions mapped to multiple codes**: 430
  - 'WASHINGTON': 31 different codes
  - 'LINCOLN': 22 different codes
  - 'JEFFERSON': 22 different codes
  - 'JACKSON': 21 different codes
  - 'FRANKLIN': 19 different codes
- **Codes mapped to multiple descriptions**: 165
  - '005': 44 different descriptions
  - '009': 43 different descriptions
  - '017': 43 different descriptions
  - '003': 43 different descriptions
  - '007': 43 different descriptions

### Accessions: duty_station_county <-> duty_station_county_code
- **Descriptions mapped to multiple codes**: 395
  - 'WASHINGTON': 30 different codes
  - 'JEFFERSON': 21 different codes
  - 'LINCOLN': 20 different codes
  - 'JACKSON': 20 different codes
  - 'FRANKLIN': 19 different codes
- **Codes mapped to multiple descriptions**: 152
  - '005': 43 different descriptions
  - '009': 42 different descriptions
  - '011': 42 different descriptions
  - '007': 42 different descriptions
  - '017': 42 different descriptions

### Separations: duty_station_county <-> duty_station_county_code
- **Descriptions mapped to multiple codes**: 411
  - 'WASHINGTON': 31 different codes
  - 'JEFFERSON': 22 different codes
  - 'JACKSON': 21 different codes
  - 'LINCOLN': 21 different codes
  - 'FRANKLIN': 19 different codes
- **Codes mapped to multiple descriptions**: 158
  - '005': 44 different descriptions
  - '009': 43 different descriptions
  - '007': 42 different descriptions
  - '003': 42 different descriptions
  - '017': 42 different descriptions

### Employment: duty_station_country <-> duty_station_country_code
- **Descriptions mapped to multiple codes**: 1
  - 'UNITED STATES': 2 different codes
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions

### Separations: duty_station_country <-> duty_station_country_code
- **Descriptions mapped to multiple codes**: 1
  - 'UNITED STATES': 2 different codes
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 3 different descriptions

### Employment: core_based_statistical_area <-> core_based_statistical_area_code
- **Descriptions mapped to multiple codes**: 195
  - 'NULL': 51 different codes
  - 'VIRGINIA BEACH-NORFOLK-NEWPORT NEWS, VA-NC METROPOLITAN STATISTICAL AREA': 3 different codes
  - 'BLUFFTON, IN MICROPOLITAN STATISTICAL AREA': 3 different codes
  - 'LUBBOCK, TX': 3 different codes
  - 'CLEVELAND, OH': 3 different codes
- **Codes mapped to multiple descriptions**: 906
  - 'NULL': 120 different descriptions
  - '35620': 4 different descriptions
  - '19100': 4 different descriptions
  - '44140': 4 different descriptions
  - '41540': 4 different descriptions

### Accessions: core_based_statistical_area <-> core_based_statistical_area_code
- **Descriptions mapped to multiple codes**: 104
  - 'NULL': 29 different codes
  - 'LOUISVILLE/JEFFERSON COUNTY, KY-IN': 3 different codes
  - 'CLEVELAND, OH': 3 different codes
  - 'BEND, OR': 3 different codes
  - 'DES MOINES-WEST DES MOINES, IA METROPOLITAN STATISTICAL AREA': 2 different codes
- **Codes mapped to multiple descriptions**: 868
  - 'NULL': 56 different descriptions
  - '19100': 4 different descriptions
  - '44140': 4 different descriptions
  - '35620': 4 different descriptions
  - '41540': 4 different descriptions

### Separations: core_based_statistical_area <-> core_based_statistical_area_code
- **Descriptions mapped to multiple codes**: 106
  - 'NULL': 29 different codes
  - 'BEND, OR': 3 different codes
  - 'CLEVELAND, OH': 3 different codes
  - 'BRIGHAM CITY, UT-ID': 3 different codes
  - 'DAYTON-KETTERING, OH METROPOLITAN STATISTICAL AREA': 2 different codes
- **Codes mapped to multiple descriptions**: 872
  - 'NULL': 51 different descriptions
  - '41540': 4 different descriptions
  - '35620': 4 different descriptions
  - '44140': 4 different descriptions
  - '36260': 3 different descriptions

### Employment: consolidated_statistical_area <-> consolidated_statistical_area_code
- **Descriptions mapped to multiple codes**: 121
  - 'NULL': 54 different codes
  - 'ATLANTA-ATHENS-CLARKE COUNTY-SANDY SPRINGS, GA-AL COMBINED STATISTICAL AREA': 4 different codes
  - 'MONTGOMERY-SELMA-ALEXANDER CITY, AL COMBINED STATISTICAL AREA': 3 different codes
  - 'WASHINGTON-BALTIMORE-ARLINGTON, DC-MD-VA-WV-PA': 3 different codes
  - 'CHARLOTTE-CONCORD, NC-SC': 3 different codes
- **Codes mapped to multiple descriptions**: 182
  - 'NULL': 105 different descriptions
  - '122': 5 different descriptions
  - '408': 4 different descriptions
  - '534': 4 different descriptions
  - '314': 4 different descriptions

### Accessions: consolidated_statistical_area <-> consolidated_statistical_area_code
- **Descriptions mapped to multiple codes**: 89
  - 'NULL': 43 different codes
  - 'ALLENTOWN-BETHLEHEM-EAST STROUDSBURG, PA-NJ': 3 different codes
  - 'ATLANTA-ATHENS-CLARKE COUNTY-SANDY SPRINGS, GA-AL COMBINED STATISTICAL AREA': 3 different codes
  - 'SALISBURY-CAMBRIDGE, MD-DE COMBINED STATISTICAL AREA': 3 different codes
  - 'GREENVILLE-KINSTON-WASHINGTON, NC COMBINED STATISTICAL AREA': 3 different codes
- **Codes mapped to multiple descriptions**: 180
  - 'NULL': 69 different descriptions
  - '122': 5 different descriptions
  - '534': 4 different descriptions
  - '548': 4 different descriptions
  - '106': 4 different descriptions

### Separations: consolidated_statistical_area <-> consolidated_statistical_area_code
- **Descriptions mapped to multiple codes**: 88
  - 'NULL': 43 different codes
  - 'SCOTTSBORO-FORT PAYNE, AL COMBINED STATISTICAL AREA': 3 different codes
  - 'COLUMBUS-AUBURN-OPELIKA, GA-AL': 3 different codes
  - 'CHARLOTTE-CONCORD, NC-SC': 3 different codes
  - 'HUNTSVILLE-DECATUR-ALBERTVILLE, AL-TN': 3 different codes
- **Codes mapped to multiple descriptions**: 177
  - 'NULL': 73 different descriptions
  - '106': 4 different descriptions
  - '350': 4 different descriptions
  - '534': 4 different descriptions
  - '314': 4 different descriptions
- **Codes mapped to multiple descriptions**: 12
  - 'HU': 2 different descriptions
  - 'RA': 2 different descriptions
  - 'PX': 2 different descriptions
  - 'CL': 2 different descriptions
  - 'DG': 2 different descriptions

### Accessions: locality_pay_area <-> locality_pay_area_code
- **Descriptions mapped to multiple codes**: 1
  - 'NULL': 7 different codes
- **Codes mapped to multiple descriptions**: 19
  - 'AU': 3 different descriptions
  - 'NULL': 2 different descriptions
  - 'WA': 2 different descriptions
  - 'BU': 2 different descriptions
  - 'PX': 2 different descriptions

### Separations: locality_pay_area <-> locality_pay_area_code
- **Descriptions mapped to multiple codes**: 2
  - 'NULL': 5 different codes
  - 'DAVENPORT-MOLINE-ROCK ISLAND, IA-IL': 2 different codes
- **Codes mapped to multiple descriptions**: 18
  - 'ZX': 3 different descriptions
  - 'NULL': 2 different descriptions
  - 'BO': 2 different descriptions
  - 'WA': 2 different descriptions
  - 'SD': 2 different descriptions

### Employment: occupational_series <-> occupational_series_code
- **Descriptions mapped to multiple codes**: 1
  - 'ELECTRICIAN': 2 different codes

### Accessions: occupational_series <-> occupational_series_code
- **Descriptions mapped to multiple codes**: 1
  - 'ELECTRICIAN': 2 different codes
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions

### Separations: occupational_series <-> occupational_series_code
- **Descriptions mapped to multiple codes**: 2
  - 'NULL': 4 different codes
  - 'ELECTRICIAN': 2 different codes
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions

### Employment: pay_plan <-> pay_plan_code
- **Descriptions mapped to multiple codes**: 3
  - 'DEMONSTRATION ADMINISTRATIVE': 2 different codes
  - 'DEMONSTRATION GENERAL SUPPORT': 2 different codes
  - 'ADMINISTRATIVE SUPPORT': 2 different codes
- **Codes mapped to multiple descriptions**: 2
  - 'GL': 2 different descriptions
  - 'NULL': 2 different descriptions

### Accessions: pay_plan <-> pay_plan_code
- **Descriptions mapped to multiple codes**: 3
  - 'DEMONSTRATION ADMINISTRATIVE': 2 different codes
  - 'DEMONSTRATION GENERAL SUPPORT': 2 different codes
  - 'ADMINISTRATIVE SUPPORT': 2 different codes
- **Codes mapped to multiple descriptions**: 2
  - 'GL': 2 different descriptions
  - 'NULL': 2 different descriptions

### Separations: pay_plan <-> pay_plan_code
- **Descriptions mapped to multiple codes**: 3
  - 'DEMONSTRATION ADMINISTRATIVE': 2 different codes
  - 'ADMINISTRATIVE SUPPORT': 2 different codes
  - 'DEMONSTRATION GENERAL SUPPORT': 2 different codes
- **Codes mapped to multiple descriptions**: 2
  - 'GL': 2 different descriptions
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions

### Employment: bargaining_unit <-> bargaining_unit_code
- **Descriptions mapped to multiple codes**: 54
  - 'HEADQUARTERS; WASHINGTON, DC': 20 different codes
  - 'BUREAU OF ENGRAVING AND PRINTING': 17 different codes
  - 'GPO; WASHINGTON, DC': 13 different codes
  - 'FEDERAL AVIATION ADMINISTRATION': 5 different codes
  - 'CENTRAL OFFICE; WASHINGTON, DC': 5 different codes
- **Codes mapped to multiple descriptions**: 87
  - '1859': 3 different descriptions
  - '5586': 3 different descriptions
  - '2169': 3 different descriptions
  - '1050': 3 different descriptions
  - '1043': 2 different descriptions

### Accessions: bargaining_unit <-> bargaining_unit_code
- **Descriptions mapped to multiple codes**: 46
  - 'HEADQUARTERS; WASHINGTON, DC': 20 different codes
  - 'BUREAU OF ENGRAVING AND PRINTING': 13 different codes
  - 'GPO; WASHINGTON, DC': 10 different codes
  - 'CENTRAL OFFICE; WASHINGTON, DC': 5 different codes
  - 'FEDERAL AVIATION ADMINISTRATION': 4 different codes
- **Codes mapped to multiple descriptions**: 138
  - '1272': 5 different descriptions
  - '2693': 4 different descriptions
  - '2457': 4 different descriptions
  - '2009': 3 different descriptions
  - '5901': 3 different descriptions

### Separations: bargaining_unit <-> bargaining_unit_code
- **Descriptions mapped to multiple codes**: 53
  - 'HEADQUARTERS; WASHINGTON, DC': 20 different codes
  - 'BUREAU OF ENGRAVING AND PRINTING': 18 different codes
  - 'GPO; WASHINGTON, DC': 13 different codes
  - 'CENTRAL OFFICE; WASHINGTON, DC': 5 different codes
  - 'FEDERAL AVIATION ADMINISTRATION': 5 different codes
- **Codes mapped to multiple descriptions**: 191
  - '1272': 5 different descriptions
  - '2693': 4 different descriptions
  - '2457': 4 different descriptions
  - '1033': 3 different descriptions
  - '2723': 3 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions
- **Codes mapped to multiple descriptions**: 1
  - 'NULL': 2 different descriptions

## High Cardinality Columns (SUSPECTED - May indicate data quality issues)
- **Employment.duty_station_code**: 20661 distinct values
  - **Note**: Very high cardinality - verify if free-text or code explosion
- **Separations.duty_station_code**: 14688 distinct values
  - **Note**: Very high cardinality - verify if free-text or code explosion
- **Employment.duty_station_city**: 13063 distinct values
  - **Note**: Very high cardinality - verify if free-text or code explosion
- **Accessions.duty_station_code**: 12608 distinct values
  - **Note**: Very high cardinality - verify if free-text or code explosion
- **Separations.duty_station_city**: 9947 distinct values
  - **Note**: Very high cardinality - verify if free-text or code explosion
- **Accessions.duty_station_city**: 8735 distinct values
  - **Note**: Very high cardinality - verify if free-text or code explosion
- **Employment.core_based_statistical_area**: 1852 distinct values
  - **Note**: Very high cardinality - verify if free-text or code explosion
- **Separations.core_based_statistical_area**: 1824 distinct values
  - **Note**: Very high cardinality - verify if free-text or code explosion
- **Employment.duty_station_county**: 1823 distinct values
  - **Note**: Very high cardinality - verify if free-text or code explosion
- **Accessions.core_based_statistical_area**: 1821 distinct values
  - **Note**: Very high cardinality - verify if free-text or code explosion
- **Separations.duty_station_county**: 1776 distinct values
  - **Note**: Very high cardinality - verify if free-text or code explosion
- **Accessions.duty_station_county**: 1734 distinct values
  - **Note**: Very high cardinality - verify if free-text or code explosion
- **Employment.core_based_statistical_area_code**: 1009 distinct values
  - **Note**: Very high cardinality - verify if free-text or code explosion
- **Separations.core_based_statistical_area_code**: 999 distinct values
- **Accessions.core_based_statistical_area_code**: 991 distinct values
- **Employment.personnel_office_identifier_code**: 862 distinct values
- **Accessions.personnel_office_identifier_code**: 848 distinct values
- **Separations.personnel_office_identifier_code**: 825 distinct values
- **Separations.bargaining_unit**: 699 distinct values
- **Employment.occupational_series_code**: 678 distinct values
- **Employment.occupational_series**: 677 distinct values
- **Separations.occupational_series_code**: 669 distinct values
- **Separations.occupational_series**: 666 distinct values
- **Employment.bargaining_unit_code**: 657 distinct values
- **Accessions.occupational_series**: 644 distinct values
- **Accessions.occupational_series_code**: 644 distinct values
- **Employment.bargaining_unit**: 640 distinct values
- **Separations.bargaining_unit_code**: 597 distinct values
- **Accessions.bargaining_unit**: 596 distinct values
- **Employment.agency_subelement_code**: 575 distinct values
- **Separations.agency_subelement_code**: 557 distinct values
- **Employment.agency_subelement**: 556 distinct values
- **Accessions.agency_subelement_code**: 549 distinct values
- **Separations.agency_subelement**: 540 distinct values
- **Accessions.agency_subelement**: 533 distinct values
- **Accessions.bargaining_unit_code**: 530 distinct values
- **Employment.consolidated_statistical_area**: 358 distinct values
- **Accessions.consolidated_statistical_area**: 358 distinct values
- **Separations.consolidated_statistical_area**: 357 distinct values
- **Employment.duty_station_county_code**: 328 distinct values
- **Separations.duty_station_county_code**: 316 distinct values
- **Accessions.duty_station_county_code**: 309 distinct values
- **Employment.grade**: 231 distinct values
- **Employment.duty_station_state_country_territory_code**: 228 distinct values
- **Separations.grade**: 217 distinct values
- **Employment.consolidated_statistical_area_code**: 208 distinct values
- **Accessions.consolidated_statistical_area_code**: 208 distinct values
- **Separations.consolidated_statistical_area_code**: 208 distinct values
- **Separations.duty_station_state_country_territory_code**: 188 distinct values
- **Employment.pay_plan_code**: 182 distinct values
- **Employment.pay_plan**: 181 distinct values
- **Separations.pay_plan_code**: 177 distinct values
- **Separations.pay_plan**: 176 distinct values
- **Employment.duty_station_country**: 172 distinct values
- **Employment.duty_station_country_code**: 172 distinct values
- **Accessions.pay_plan_code**: 165 distinct values
- **Accessions.pay_plan**: 164 distinct values
- **Accessions.grade**: 162 distinct values
- **Employment.agency**: 136 distinct values
- **Employment.agency_code**: 134 distinct values
- **Employment.department**: 133 distinct values
- **Separations.agency**: 133 distinct values
- **Separations.duty_station_country**: 133 distinct values
- **Employment.department_code**: 132 distinct values
- **Separations.duty_station_country_code**: 132 distinct values
- **Accessions.agency**: 131 distinct values
- **Separations.agency_code**: 131 distinct values
- **Separations.department**: 130 distinct values
- **Accessions.agency_code**: 129 distinct values
- **Separations.department_code**: 129 distinct values
- **Accessions.department**: 128 distinct values
- **Accessions.department_code**: 127 distinct values
- **Accessions.duty_station_state_country_territory_code**: 127 distinct values
- **Employment.step_or_rate_type**: 117 distinct values
- **Employment.step_or_rate_type_code**: 116 distinct values

## Rare Categories (<0.1% frequency - SUSPECTED)
- **Employment.agency**: 106 rare categories (1.25% of records)
- **Employment.agency_code**: 104 rare categories (1.25% of records)
- **Employment.agency_subelement**: 419 rare categories (7.72% of records)
- **Employment.agency_subelement_code**: 441 rare categories (8.01% of records)
- **Employment.bargaining_unit**: 603 rare categories (4.33% of records)
- **Employment.bargaining_unit_code**: 617 rare categories (4.91% of records)
- **Employment.consolidated_statistical_area**: 262 rare categories (6.36% of records)
- **Employment.consolidated_statistical_area_code**: 133 rare categories (3.15% of records)
- **Employment.core_based_statistical_area**: 1747 rare categories (15.25% of records)
- **Employment.core_based_statistical_area_code**: 914 rare categories (10.17% of records)
- **Employment.department**: 106 rare categories (1.25% of records)
- **Employment.department_code**: 105 rare categories (1.25% of records)
- **Employment.duty_station_city**: 12947 rare categories (21.37% of records)
- **Employment.duty_station_code**: 20551 rare categories (23.28% of records)
- **Employment.duty_station_county**: 1704 rare categories (13.79% of records)
- **Employment.duty_station_county_code**: 241 rare categories (2.64% of records)
- **Employment.grade**: 200 rare categories (1.46% of records)
- **Employment.occupational_series**: 526 rare categories (10.81% of records)
- **Employment.occupational_series_code**: 527 rare categories (10.81% of records)
- **Employment.pay_plan**: 142 rare categories (2.59% of records)
- **Employment.pay_plan_code**: 145 rare categories (2.74% of records)
- **Employment.personnel_office_identifier_code**: 699 rare categories (15.12% of records)
- **Accessions.agency**: 101 rare categories (1.23% of records)
- **Accessions.agency_code**: 99 rare categories (1.23% of records)
- **Accessions.agency_subelement**: 402 rare categories (7.15% of records)
- **Accessions.agency_subelement_code**: 420 rare categories (7.21% of records)
- **Accessions.bargaining_unit**: 564 rare categories (4.46% of records)
- **Accessions.bargaining_unit_code**: 496 rare categories (4.79% of records)
- **Accessions.consolidated_statistical_area**: 258 rare categories (6.62% of records)
- **Accessions.consolidated_statistical_area_code**: 134 rare categories (3.36% of records)
- **Accessions.core_based_statistical_area**: 1707 rare categories (16.87% of records)
- **Accessions.core_based_statistical_area_code**: 892 rare categories (11.48% of records)
- **Accessions.department**: 101 rare categories (1.23% of records)
- **Accessions.department_code**: 100 rare categories (1.23% of records)
- **Accessions.duty_station_city**: 8623 rare categories (23.89% of records)
- **Accessions.duty_station_code**: 12499 rare categories (25.52% of records)
- **Accessions.duty_station_county**: 1614 rare categories (16.10% of records)
- **Accessions.duty_station_county_code**: 222 rare categories (2.69% of records)
- **Accessions.grade**: 138 rare categories (1.19% of records)
- **Accessions.occupational_series**: 479 rare categories (9.07% of records)
- **Accessions.occupational_series_code**: 479 rare categories (9.07% of records)
- **Accessions.pay_plan**: 124 rare categories (2.02% of records)
- **Accessions.pay_plan_code**: 127 rare categories (2.15% of records)
- **Accessions.personnel_office_identifier_code**: 678 rare categories (15.79% of records)
- **Separations.agency**: 101 rare categories (1.33% of records)
- **Separations.agency_code**: 99 rare categories (1.33% of records)
- **Separations.agency_subelement**: 399 rare categories (8.15% of records)
- **Separations.agency_subelement_code**: 423 rare categories (8.78% of records)
- **Separations.bargaining_unit**: 663 rare categories (4.69% of records)
- **Separations.bargaining_unit_code**: 557 rare categories (5.08% of records)
- **Separations.consolidated_statistical_area**: 265 rare categories (6.44% of records)
- **Separations.consolidated_statistical_area_code**: 136 rare categories (3.43% of records)
- **Separations.core_based_statistical_area**: 1723 rare categories (16.53% of records)
- **Separations.core_based_statistical_area_code**: 906 rare categories (11.59% of records)
- **Separations.department**: 101 rare categories (1.34% of records)
- **Separations.department_code**: 100 rare categories (1.34% of records)
- **Separations.duty_station_city**: 9843 rare categories (25.41% of records)
- **Separations.duty_station_code**: 14587 rare categories (27.11% of records)
- **Separations.duty_station_county**: 1659 rare categories (16.42% of records)
- **Separations.duty_station_county_code**: 230 rare categories (2.89% of records)
- **Separations.grade**: 187 rare categories (1.14% of records)
- **Separations.occupational_series**: 505 rare categories (10.36% of records)
- **Separations.occupational_series_code**: 508 rare categories (10.29% of records)
- **Separations.pay_plan**: 135 rare categories (2.54% of records)
- **Separations.pay_plan_code**: 138 rare categories (2.64% of records)
- **Separations.personnel_office_identifier_code**: 663 rare categories (17.40% of records)

## Temporal Anomalies (SUSPECTED - Categories appearing/disappearing)

### Employment.agency
- **New categories appeared**: 20
  - 'CIVIL RIGHTS COLD CASE REVIEW BOARD' first seen in 202303
  - 'COMMISSION ON THE STATE' first seen in 202303
  - 'COUNCIL OF ECONOMIC ADVISERS' first seen in 202505
- **Categories disappeared**: 20
  - 'COMMISSION ON THE STATE' last seen in 202310
  - 'COUNCIL OF ECONOMIC ADVISERS' last seen in 202504
  - 'COUNCIL OF INSP. GEN. ON INTEG.& EFFIC.' last seen in 202210

### Employment.department
- **New categories appeared**: 20
  - 'CIVIL RIGHTS COLD CASE REVIEW BOARD (CRCCRB)' first seen in 202303
  - 'COMMISSION ON THE STATE OF U.S. OLYMPICS AND PARALYMPICS (CSUSOP)' first seen in 202303
  - 'COUNCIL OF ECONOMIC ADVISERS' first seen in 202505
- **Categories disappeared**: 20
  - 'COMMISSION ON THE STATE OF U.S. OLYMPICS AND PARALYMPICS (CSUSOP)' last seen in 202310
  - 'COUNCIL OF ECONOMIC ADVISERS' last seen in 202504
  - 'COUNCIL OF THE INSPECTORS GENERAL ON INTEGRITY AND EFFICIENCY' last seen in 202210

### Employment.pay_plan
- **New categories appeared**: 20
  - 'CONTRACT EDUCATION--SCHOOL YEAR' first seen in 202206
  - 'CONTRACT EDUCATION--SCHOOL YEAR' first seen in 202602
  - 'CONTRACT EDUCATION--YEAR LONG' first seen in 202206
- **Categories disappeared**: 12
  - 'CONTRACT EDUCATION--SCHOOL YEAR' last seen in 202504
  - 'CONTRACT EDUCATION--YEAR LONG' last seen in 202504
  - 'EXCEPTED SERVICE POSITIONS DESIGNATED AND PAID RATES OF BASIC PAY UNDER THE DEPARTMENT OF ENERGY'S (DOE)' last seen in 202505

### Employment.grade
- **New categories appeared**: 20
  - '19' first seen in 202301
  - '1A' first seen in 202411
  - '2A' first seen in 202506
- **Categories disappeared**: 20
  - '19' last seen in 202208
  - '1A' last seen in 202510
  - '2A' last seen in 202510

### Employment.appointment_type
- **New categories appeared**: 3
  - 'LIMITED EMERGENCY (SENIOR EXECUTIVE SERVICE NONPERMANENT)' first seen in 202503
  - 'SCHEDULE POLICY/CAREER (EXCEPTED SERVICE NONPERMANENT)' first seen in 202606
  - 'SCHEDULE POLICY/CAREER (EXCEPTED SERVICE PERMANENT)' first seen in 202606
- **Categories disappeared**: 1
  - 'LIMITED EMERGENCY (SENIOR EXECUTIVE SERVICE NONPERMANENT)' last seen in 202505

### Employment.work_schedule
- **New categories appeared**: 7
  - 'BAYLOR PLAN' first seen in 202307
  - 'BAYLOR PLAN' first seen in 202309
  - 'BAYLOR PLAN' first seen in 202411
- **Categories disappeared**: 7
  - 'BAYLOR PLAN' last seen in 202303
  - 'BAYLOR PLAN' last seen in 202308
  - 'BAYLOR PLAN' last seen in 202311

### Employment.tenure
- **New categories appeared**: 1
  - 'NO DATA REPORTED' first seen in 202504

### Employment.age_bracket
- **New categories appeared**: 4
  - 'UNSPECIFIED' first seen in 202203
  - 'UNSPECIFIED' first seen in 202208
  - 'UNSPECIFIED' first seen in 202301
- **Categories disappeared**: 4
  - 'UNSPECIFIED' last seen in 202204
  - 'UNSPECIFIED' last seen in 202210
  - 'UNSPECIFIED' last seen in 202302

### Accessions.agency
- **New categories appeared**: 20
  - 'ADMIN CONFERENCE OF THE UNITED STATES' first seen in 202202
  - 'ADMIN CONFERENCE OF THE UNITED STATES' first seen in 202207
  - 'ADMIN CONFERENCE OF THE UNITED STATES' first seen in 202211
- **Categories disappeared**: 20
  - 'ADMIN CONFERENCE OF THE UNITED STATES' last seen in 202203
  - 'ADMIN CONFERENCE OF THE UNITED STATES' last seen in 202208
  - 'ADMIN CONFERENCE OF THE UNITED STATES' last seen in 202212

### Accessions.department
- **New categories appeared**: 20
  - 'ADMINISTRATIVE CONFERENCE OF THE UNITED STATES' first seen in 202202
  - 'ADMINISTRATIVE CONFERENCE OF THE UNITED STATES' first seen in 202207
  - 'ADMINISTRATIVE CONFERENCE OF THE UNITED STATES' first seen in 202211
- **Categories disappeared**: 20
  - 'ADMINISTRATIVE CONFERENCE OF THE UNITED STATES' last seen in 202203
  - 'ADMINISTRATIVE CONFERENCE OF THE UNITED STATES' last seen in 202208
  - 'ADMINISTRATIVE CONFERENCE OF THE UNITED STATES' last seen in 202212

### Accessions.pay_plan
- **New categories appeared**: 20
  - 'ADMINISTRATION SUPPORT' first seen in 202508
  - 'ADMINISTRATION SUPPORT' first seen in 202512
  - 'ADMINISTRATIVE' first seen in 202504
- **Categories disappeared**: 20
  - 'ADMINISTRATION SUPPORT' last seen in 202506
  - 'ADMINISTRATION SUPPORT' last seen in 202510
  - 'ADMINISTRATIVE' last seen in 202502

### Accessions.grade
- **New categories appeared**: 20
  - '16' first seen in 202406
  - '16' first seen in 202507
  - '17' first seen in 202204
- **Categories disappeared**: 20
  - '16' last seen in 202405
  - '16' last seen in 202504
  - '17' last seen in 202203

### Accessions.appointment_type
- **New categories appeared**: 20
  - 'EXECUTIVE (EXCEPTED SERVICE PERMANENT)' first seen in 202211
  - 'EXECUTIVE (EXCEPTED SERVICE PERMANENT)' first seen in 202305
  - 'EXECUTIVE (EXCEPTED SERVICE PERMANENT)' first seen in 202312
- **Categories disappeared**: 20
  - 'EXECUTIVE (EXCEPTED SERVICE PERMANENT)' last seen in 202304
  - 'EXECUTIVE (EXCEPTED SERVICE PERMANENT)' last seen in 202311
  - 'EXECUTIVE (EXCEPTED SERVICE PERMANENT)' last seen in 202401

### Accessions.work_schedule
- **New categories appeared**: 17
  - 'BAYLOR PLAN' first seen in 202206
  - 'BAYLOR PLAN' first seen in 202407
  - 'NO DATA REPORTED' first seen in 202608
- **Categories disappeared**: 17
  - 'BAYLOR PLAN' last seen in 202207
  - 'BAYLOR PLAN' last seen in 202408
  - 'NULL' last seen in 202212

### Accessions.occupational_category
- **New categories appeared**: 1
  - 'NO DATA REPORTED' first seen in 202608

### Accessions.tenure
- **New categories appeared**: 1
  - 'NO DATA REPORTED' first seen in 202608

### Accessions.accession_category
- **New categories appeared**: 9
  - 'TRANSFER IN - MASS TRANSFER' first seen in 202205
  - 'TRANSFER IN - MASS TRANSFER' first seen in 202207
  - 'TRANSFER IN - MASS TRANSFER' first seen in 202301
- **Categories disappeared**: 9
  - 'TRANSFER IN - MASS TRANSFER' last seen in 202206
  - 'TRANSFER IN - MASS TRANSFER' last seen in 202212
  - 'TRANSFER IN - MASS TRANSFER' last seen in 202305

### Separations.agency
- **New categories appeared**: 20
  - 'ADMIN CONFERENCE OF THE UNITED STATES' first seen in 202206
  - 'ADMIN CONFERENCE OF THE UNITED STATES' first seen in 202211
  - 'ADMIN CONFERENCE OF THE UNITED STATES' first seen in 202306
- **Categories disappeared**: 20
  - 'ADMIN CONFERENCE OF THE UNITED STATES' last seen in 202210
  - 'ADMIN CONFERENCE OF THE UNITED STATES' last seen in 202212
  - 'ADMIN CONFERENCE OF THE UNITED STATES' last seen in 202307

### Separations.department
- **New categories appeared**: 20
  - 'ADMINISTRATIVE CONFERENCE OF THE UNITED STATES' first seen in 202206
  - 'ADMINISTRATIVE CONFERENCE OF THE UNITED STATES' first seen in 202211
  - 'ADMINISTRATIVE CONFERENCE OF THE UNITED STATES' first seen in 202306
- **Categories disappeared**: 20
  - 'ADMINISTRATIVE CONFERENCE OF THE UNITED STATES' last seen in 202210
  - 'ADMINISTRATIVE CONFERENCE OF THE UNITED STATES' last seen in 202212
  - 'ADMINISTRATIVE CONFERENCE OF THE UNITED STATES' last seen in 202307

### Separations.pay_plan
- **New categories appeared**: 20
  - 'ADMINISTRATIVE APPEALS JUDGES' first seen in 202206
  - 'ADMINISTRATIVE APPEALS JUDGES' first seen in 202212
  - 'ADMINISTRATIVE APPEALS JUDGES' first seen in 202303
- **Categories disappeared**: 20
  - 'ADMINISTRATIVE APPEALS JUDGES' last seen in 202207
  - 'ADMINISTRATIVE APPEALS JUDGES' last seen in 202301
  - 'ADMINISTRATIVE APPEALS JUDGES' last seen in 202304

### Separations.grade
- **New categories appeared**: 20
  - '18' first seen in 202206
  - '18' first seen in 202210
  - '18' first seen in 202212
- **Categories disappeared**: 20
  - '18' last seen in 202204
  - '18' last seen in 202208
  - '18' last seen in 202211

### Separations.appointment_type
- **New categories appeared**: 20
  - 'EXECUTIVE (EXCEPTED SERVICE PERMANENT)' first seen in 202202
  - 'EXECUTIVE (EXCEPTED SERVICE PERMANENT)' first seen in 202207
  - 'EXECUTIVE (EXCEPTED SERVICE PERMANENT)' first seen in 202304
- **Categories disappeared**: 20
  - 'EXECUTIVE (EXCEPTED SERVICE PERMANENT)' last seen in 202203
  - 'EXECUTIVE (EXCEPTED SERVICE PERMANENT)' last seen in 202208
  - 'EXECUTIVE (EXCEPTED SERVICE PERMANENT)' last seen in 202305

### Separations.work_schedule
- **New categories appeared**: 9
  - 'BAYLOR PLAN' first seen in 202207
  - 'BAYLOR PLAN' first seen in 202210
  - 'NO DATA REPORTED' first seen in 202206
- **Categories disappeared**: 9
  - 'BAYLOR PLAN' last seen in 202208
  - 'BAYLOR PLAN' last seen in 202211
  - 'NO DATA REPORTED' last seen in 202205

### Separations.occupational_category
- **New categories appeared**: 8
  - 'NO DATA REPORTED' first seen in 202206
  - 'NO DATA REPORTED' first seen in 202210
  - 'NO DATA REPORTED' first seen in 202302
- **Categories disappeared**: 9
  - 'NO DATA REPORTED' last seen in 202205
  - 'NO DATA REPORTED' last seen in 202208
  - 'NO DATA REPORTED' last seen in 202301

### Separations.tenure
- **New categories appeared**: 10
  - 'NO DATA REPORTED' first seen in 202407
  - 'NO DATA REPORTED' first seen in 202409
  - 'NO DATA REPORTED' first seen in 202608
- **Categories disappeared**: 10
  - 'NO DATA REPORTED' last seen in 202408
  - 'NO DATA REPORTED' last seen in 202410
  - 'NULL' last seen in 202209

### Separations.age_bracket
- **New categories appeared**: 1
  - 'UNSPECIFIED' first seen in 202606
- **Categories disappeared**: 1
  - 'UNSPECIFIED' last seen in 202607

### Separations.separation_category
- **New categories appeared**: 4
  - 'REDUCTION IN FORCE (RIF)' first seen in 202206
  - 'REDUCTION IN FORCE (RIF)' first seen in 202209
  - 'REDUCTION IN FORCE (RIF)' first seen in 202309
- **Categories disappeared**: 4
  - 'REDUCTION IN FORCE (RIF)' last seen in 202205
  - 'REDUCTION IN FORCE (RIF)' last seen in 202208
  - 'REDUCTION IN FORCE (RIF)' last seen in 202308

## Cross-Dataset Category Distribution Divergence (SUSPECTED)

### age_bracket
- **65 OR MORE**: Employment=5.5%, Accessions=2.5%, Separations=12.6%
- **20-24**: Employment=2.3%, Accessions=13.5%, Separations=6.4%
- **60-64**: Employment=9.5%, Accessions=3.4%, Separations=13.9%

### appointment_type
- **CAREER-CONDITIONAL (COMPETITIVE SERVICE PERMANENT)**: Employment=12.3%, Accessions=38.3%, Separations=15.0%
- **CAREER (COMPETITIVE SERVICE PERMANENT)**: Employment=53.8%, Accessions=9.0%, Separations=42.3%

### appointment_type_code
- **15**: Employment=12.3%, Accessions=38.3%, Separations=15.0%
- **10**: Employment=53.8%, Accessions=9.0%, Separations=42.3%

### education_level
- **HIGH SCHOOL GRADUATE OR CERTIFICATE OF EQUIVALENCY**: Employment=26.8%, Accessions=38.6%, Separations=31.9%

### education_level_bracket
- **HIGH SCHOOL OR LESS**: Employment=28.6%, Accessions=40.0%, Separations=33.7%

### education_level_code
- **04**: Employment=26.8%, Accessions=38.6%, Separations=31.9%

### flsa_category
- **NONEXEMPT EMPLOYEE**: Employment=43.0%, Accessions=59.5%, Separations=49.5%
- **EXEMPT EMPLOYEE**: Employment=57.0%, Accessions=40.4%, Separations=50.4%

### flsa_category_code
- **E**: Employment=57.0%, Accessions=40.4%, Separations=50.4%
- **N**: Employment=43.0%, Accessions=59.5%, Separations=49.5%

### nsftp_indicator
- **Y**: Employment=90.8%, Accessions=67.3%, Separations=73.5%
- **N**: Employment=9.2%, Accessions=32.7%, Separations=26.5%

### occupational_category
- **PROFESSIONAL**: Employment=28.3%, Accessions=23.8%, Separations=13.1%
- **ADMINISTRATIVE**: Employment=39.1%, Accessions=27.3%, Separations=18.5%
- **NO DATA REPORTED**: Employment=0.0%, Accessions=0.0%, Separations=30.7%

### occupational_category_code
- **P**: Employment=28.3%, Accessions=23.8%, Separations=13.1%
- **A**: Employment=39.1%, Accessions=27.3%, Separations=18.5%

### step_or_rate_type
- **RATE 01**: Employment=12.4%, Accessions=56.7%, Separations=21.4%

### step_or_rate_type_code
- **01**: Employment=12.4%, Accessions=56.7%, Separations=21.4%

### supervisory_status
- **ALL OTHER POSITIONS**: Employment=83.9%, Accessions=95.6%, Separations=87.0%

### supervisory_status_code
- **8**: Employment=83.9%, Accessions=95.6%, Separations=87.0%

### tenure
- **NO TENURE GROUP - EMPLOYEES (E.G., TEMPORARIES OR SES) NOT IN TENURE GROUPS 1, 2, OR 3 FOR RIF PURPOSES**: Employment=2.9%, Accessions=17.7%, Separations=14.2%
- **TENURE GROUP 2 - CAREER-CONDITIONAL OR OTHER APPT THAT IS CONDITIONAL OR REQUIRES PROBATIONARY OR TRIAL PERIOD**: Employment=16.5%, Accessions=57.7%, Separations=20.7%
- **TENURE GROUP 1 - CAREER OR SERVING AN APPOINTMENT CARRYING NO RESTRICTION OR CONDITION**: Employment=77.0%, Accessions=15.5%, Separations=58.2%

### tenure_code
- **0**: Employment=2.9%, Accessions=17.7%, Separations=14.2%
- **1**: Employment=77.0%, Accessions=15.5%, Separations=58.2%
- **2**: Employment=16.5%, Accessions=57.7%, Separations=20.7%

## Expected Missingness (NOT ISSUES - Per OPM Documentation)
- **Accessions.bargaining_unit**: 39.4% null (expected per OPM guidance)
- **Accessions.bargaining_unit_code**: 39.4% null (expected per OPM guidance)
- **Accessions.bargaining_unit_status**: 27.4% null (expected per OPM guidance)
- **Accessions.consolidated_statistical_area**: 38.3% null (expected per OPM guidance)
- **Accessions.consolidated_statistical_area_code**: 43.9% null (expected per OPM guidance)
- **Accessions.core_based_statistical_area**: 31.5% null (expected per OPM guidance)
- **Accessions.core_based_statistical_area_code**: 31.4% null (expected per OPM guidance)
- **Accessions.duty_station_city**: 27.3% null (expected per OPM guidance)
- **Accessions.duty_station_code**: 27.1% null (expected per OPM guidance)
- **Accessions.duty_station_county**: 27.6% null (expected per OPM guidance)
- **Accessions.duty_station_county_code**: 27.6% null (expected per OPM guidance)
- **Accessions.locality_pay_area**: 27.1% null (expected per OPM guidance)
- **Accessions.locality_pay_area_code**: 27.1% null (expected per OPM guidance)
- **Accessions.pathways_group**: 94.6% null (expected per OPM guidance)
- **Separations.bargaining_unit**: 40.6% null (expected per OPM guidance)
- **Separations.bargaining_unit_code**: 40.6% null (expected per OPM guidance)
- **Separations.bargaining_unit_status**: 27.1% null (expected per OPM guidance)
- **Separations.consolidated_statistical_area**: 32.2% null (expected per OPM guidance)
- **Separations.consolidated_statistical_area_code**: 38.1% null (expected per OPM guidance)
- **Separations.core_based_statistical_area**: 29.4% null (expected per OPM guidance)
- **Separations.core_based_statistical_area_code**: 29.4% null (expected per OPM guidance)
- **Separations.duty_station_city**: 27.0% null (expected per OPM guidance)
- **Separations.duty_station_code**: 26.9% null (expected per OPM guidance)
- **Separations.duty_station_county**: 27.2% null (expected per OPM guidance)
- **Separations.duty_station_county_code**: 27.2% null (expected per OPM guidance)
- **Separations.locality_pay_area**: 26.9% null (expected per OPM guidance)
- **Separations.locality_pay_area_code**: 26.9% null (expected per OPM guidance)
- **Separations.pathways_group**: 100.0% null (expected per OPM guidance)