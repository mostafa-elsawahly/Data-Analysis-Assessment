# Comprehensive Data Dictionary

Generated: 2026-11-28 01:41:43
Source: 210 column entries across 3 datasets
Official OPM definitions: 207 columns
Inferred definitions: 3 columns

## OPM Reference Sources
- **EHRI_SDM**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/#url=Enterprise-Human-Resources-Integration-Statistical-Data-Mart
- **GUIDE_FEDERAL_WORKFORCE**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **DATA_STANDARDS**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/data-standards/
- **EHRI_DD**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/#url=EHRI-Data-Dictionary
- **FEDSCOPE**: https://www.fedscope.opm.gov/
- **OPM_DCPDS**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/#url=Defense-Civilian-Personnel-Data-System

## Column Definitions by Dataset

### Employment (67 columns)

#### age_bracket
- **Business Name**: Age Bracket
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Age group of the employee in 10-year brackets (e.g., 20-29, 30-39, etc.)
- **Valid Values**: 10-year brackets: '20-29', '30-39', '40-49', '50-59', '60-69', '70-79', '80+'
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### agency
- **Business Name**: Agency Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Full name of the federal agency employing the individual
- **Valid Values**: Official agency names per OPM agency list
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM Agency codes
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: agency_code (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### agency_code
- **Business Name**: Agency Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: OPM standard 4-digit agency code (AGY/SUB-CD)
- **Valid Values**: 4-digit numeric codes (e.g., 1300=Commerce, 1400=Interior, 2000=Treasury, 3600=VA, 4700=GSA, 6800=EPA, 7000=DHS, 7500=HHS, 8000=NASA, 8600=HUD, 8900=Energy, 9100=Education, 9500=USDA, 9600=SSA, 9700=DOD)
- **Source**: OPM Agency/Subelement Code List; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### agency_subelement
- **Business Name**: Agency Subelement Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Organizational component within an agency (bureau, office, administration)
- **Valid Values**: Official subelement names per agency
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM Agency Subelement codes
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: agency_subelement_code (description)
- **Observed Avg Null %**: 0.01%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### agency_subelement_code
- **Business Name**: Agency Subelement Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: OPM standard 4-digit subelement code within agency
- **Valid Values**: 4-digit numeric codes specific to each agency
- **Source**: OPM Agency/Subelement Code List; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### annualized_adjusted_basic_pay
- **Business Name**: Annualized Adjusted Basic Pay
- **Data Type**: BIGINT
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Basic pay annualized and adjusted for locality pay, excluding premium pay, overtime, awards
- **Valid Values**: Dollar amount (typically $20,000 - $200,000+ for GS/ES/SL/ST)
- **Source**: OPM EHRI-SDM; Guide to Federal Workforce Data
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Expected Missingness**: Yes - High missingness expected for non-GS pay plans (wage, SES, etc.)
- **Observed Avg Null %**: 46.62%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 58.0
- **Notes**: Employment: BIGINT (dollars); Accessions: DOUBLE; Separations: BIGINT

#### appointment_type
- **Business Name**: Appointment Type
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Type of appointment (career, career-conditional, temporary, term, etc.)
- **Valid Values**: Career, Career-Conditional, Temporary, Term, Emergency, Schedule A/B/C/D, SES, SL/ST, etc.
- **Source**: 5 CFR Part 315; OPM Appointment Types; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/appointment-types/
- **Code/Description Pair**: appointment_type_code (description)
- **Observed Avg Null %**: 0.04%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 94.1

#### appointment_type_code
- **Business Name**: Appointment Type Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for appointment type
- **Valid Values**: OPM appointment type codes (e.g., 1=Career, 2=Career-Conditional, 3=Temp, 4=Term, etc.)
- **Source**: OPM Appointment Type codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/appointment-types/
- **Observed Avg Null %**: 0.04%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 94.1

#### bargaining_unit
- **Business Name**: Bargaining Unit Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Name of the labor union bargaining unit covering the position
- **Valid Values**: Official bargaining unit names (e.g., 'AFGE Local 12', 'NTEU Chapter 200', 'None')
- **Source**: OPM Labor Relations; EHRI-SDM Bargaining Unit codes
- **Reference**: https://www.opm.gov/policy-data-oversight/labor-management-relations/
- **Code/Description Pair**: bargaining_unit_code (description)
- **Expected Missingness**: Yes - Only for bargaining unit positions; NULL for non-covered
- **Observed Avg Null %**: 46.95%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 57.7

#### bargaining_unit_code
- **Business Name**: Bargaining Unit Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for bargaining unit
- **Valid Values**: OPM bargaining unit codes (4-digit)
- **Source**: OPM Bargaining Unit codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/labor-management-relations/
- **Expected Missingness**: Yes - Only for bargaining unit positions
- **Observed Avg Null %**: 46.97%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 57.7

#### bargaining_unit_status
- **Business Name**: Bargaining Unit Status
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Status of position relative to bargaining unit
- **Valid Values**: 1 (Covered), 2 (Not covered - exempt), 3 (Not covered - other), 4 (Not eligible)
- **Source**: OPM Labor Relations; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/labor-management-relations/
- **Expected Missingness**: Yes - Only for bargaining unit positions
- **Observed Avg Null %**: 46.91%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 57.8

#### cfo_act_agency_indicator
- **Business Name**: CFO Act Agency Indicator
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Indicates whether the agency is covered by the Chief Financial Officers Act
- **Valid Values**: Y (Yes), N (No)
- **Source**: CFO Act of 1990; OPM reporting guidance
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### consolidated_statistical_area
- **Business Name**: Consolidated Statistical Area (CSA) Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Combined Statistical Area name (multiple adjacent CBSAs)
- **Valid Values**: OMB CSA titles
- **Source**: OMB CSA delineation; OPM EHRI-SDM
- **Reference**: https://www.whitehouse.gov/omb/information-for-agencies/bulletins/
- **Code/Description Pair**: consolidated_statistical_area_code (description)
- **Expected Missingness**: Yes - Only for locations within a CSA; NULL for non-CSA areas
- **Observed Avg Null %**: 52.32%
- **Missingness Category**: Extreme (50-75%)
- **Quality Score**: 48.1

#### consolidated_statistical_area_code
- **Business Name**: Consolidated Statistical Area (CSA) Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: 3-digit CSA code per OMB
- **Valid Values**: 3-digit numeric CSA codes
- **Source**: OMB CSA delineation; OPM EHRI-SDM
- **Reference**: https://www.whitehouse.gov/omb/information-for-agencies/bulletins/
- **Expected Missingness**: Yes - Only for locations within a CSA
- **Observed Avg Null %**: 56.50%
- **Missingness Category**: Extreme (50-75%)
- **Quality Score**: 54.8

#### core_based_statistical_area
- **Business Name**: Core Based Statistical Area (CBSA) Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Metropolitan or micropolitan statistical area name per OMB delineation
- **Valid Values**: OMB CBSA titles (e.g., 'Washington-Arlington-Alexandria, DC-VA-MD-WV')
- **Source**: OMB Bulletin; OPM EHRI-SDM CBSA codes
- **Reference**: https://www.whitehouse.gov/omb/information-for-agencies/bulletins/
- **Code/Description Pair**: core_based_statistical_area_code (description)
- **Expected Missingness**: Yes - Only for locations within a CBSA; NULL for non-CBSA areas
- **Observed Avg Null %**: 48.62%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 56.1

#### core_based_statistical_area_code
- **Business Name**: Core Based Statistical Area (CBSA) Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: 5-digit CBSA code per OMB
- **Valid Values**: 5-digit numeric CBSA codes (e.g., 47900=Washington-Arlington-Alexandria)
- **Source**: OMB CBSA delineation; OPM EHRI-SDM
- **Reference**: https://www.whitehouse.gov/omb/information-for-agencies/bulletins/
- **Expected Missingness**: Yes - Only for locations within a CBSA
- **Observed Avg Null %**: 48.59%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 56.1

#### count
- **Business Name**: Record Count / Weight
- **Data Type**: BIGINT
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Number of employees represented by this record (typically 1 for microdata, weight for aggregated)
- **Valid Values**: Positive integer (usually 1)
- **Source**: Dataset metadata (derived weight field)
- **Reference**: N/A - Dataset field
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### data_month
- **Business Name**: Data Month
- **Data Type**: BIGINT
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Calendar month of the data snapshot (1-12)
- **Valid Values**: 1-12
- **Source**: Dataset metadata (derived)
- **Reference**: N/A - Dataset field
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### data_year
- **Business Name**: Data Year
- **Data Type**: BIGINT
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Calendar year of the data snapshot
- **Valid Values**: 2022, 2023, 2024, 2025, 2026
- **Source**: Dataset metadata (derived)
- **Reference**: N/A - Dataset field
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### department
- **Business Name**: Department Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Cabinet-level department or independent agency
- **Valid Values**: Official department names (e.g., Department of Defense, Department of Veterans Affairs, etc.)
- **Source**: OPM Guide to Federal Workforce Data
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: department_code (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### department_code
- **Business Name**: Department Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Code identifying the cabinet-level department
- **Valid Values**: Standard department codes
- **Source**: OPM Guide to Federal Workforce Data (derived from agency_code)
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### duty_station_city
- **Business Name**: Duty Station City
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: City name of the employee's duty station
- **Valid Values**: City names per GNIS/OPM duty station list
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: duty_station_code (description)
- **Expected Missingness**: Yes - May be NULL for overseas or non-standard locations
- **Observed Avg Null %**: 46.55%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 58.2

#### duty_station_code
- **Business Name**: Duty Station Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: OPM standard duty station code (city/county/state combination)
- **Valid Values**: OPM duty station codes (5-digit: state FIPS + city code)
- **Source**: OPM Duty Station Master File; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Expected Missingness**: Yes - May be NULL for overseas or non-standard locations
- **Observed Avg Null %**: 46.31%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 58.4

#### duty_station_country
- **Business Name**: Duty Station Country
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Country name for overseas duty stations
- **Valid Values**: Country names (e.g., Germany, Japan, Korea, United States)
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: duty_station_country_code (description)
- **Observed Avg Null %**: 46.31%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 58.4

#### duty_station_country_code
- **Business Name**: Duty Station Country Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: ISO 3166-1 alpha-2 or alpha-3 country code
- **Valid Values**: ISO country codes (US, DE, JP, KR, etc.)
- **Source**: ISO 3166; OPM EHRI-SDM
- **Reference**: https://www.iso.org/iso-3166-country-codes.html
- **Observed Avg Null %**: 46.31%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 58.4

#### duty_station_county
- **Business Name**: Duty Station County
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: County name of the employee's duty station
- **Valid Values**: County names per FIPS/OPM
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: duty_station_county_code (description)
- **Expected Missingness**: Yes - Only for US locations; NULL for overseas
- **Observed Avg Null %**: 47.01%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 57.7

#### duty_station_county_code
- **Business Name**: Duty Station County Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: FIPS county code (3-digit) within state
- **Valid Values**: FIPS 6-4 county codes (001-999 within each state)
- **Source**: FIPS 6-4; OPM EHRI-SDM
- **Reference**: https://www.census.gov/library/reference/code-lists/ansi.html
- **Expected Missingness**: Yes - Only for US locations
- **Observed Avg Null %**: 47.01%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 57.7

#### duty_station_state
- **Business Name**: Duty Station State
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Full name of the state/territory where the employee's duty station is located
- **Valid Values**: US states, DC, territories (PR, VI, GU, AS, MP), foreign countries
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM Duty Station codes
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: duty_station_state_country_territory_code (description)
- **Observed Avg Null %**: 46.31%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 58.4

#### duty_station_state_abbreviation
- **Business Name**: Duty Station State Abbreviation
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard 2-letter state/territory abbreviation
- **Valid Values**: Standard USPS abbreviations (e.g., VA, MD, DC, CA, TX)
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 46.31%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 58.4

#### duty_station_state_country_territory_code
- **Business Name**: Duty Station State/Country/Territory Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Combined code for state/country/territory
- **Valid Values**: State FIPS or country codes
- **Source**: OPM EHRI-SDM (derived)
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/#url=Enterprise-Human-Resources-Integration-Statistical-Data-Mart
- **Observed Avg Null %**: 46.31%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 58.4

#### education_level
- **Business Name**: Education Level
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Highest level of education completed by the employee
- **Valid Values**: OPM education codes: 01-17 (No formal education through Doctorate)
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM Education Level codes
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: education_level_code (description)
- **Expected Missingness**: Yes - Self-reported; may be missing
- **Observed Avg Null %**: 0.09%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 95.3

#### education_level_bracket
- **Business Name**: Education Level Bracket
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Broad grouping of education levels for reporting
- **Valid Values**: Less than HS, HS/GED, Some College, Bachelor's, Master's, Doctorate
- **Source**: OPM Guide to Federal Workforce Data (derived from education_level)
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### education_level_code
- **Business Name**: Education Level Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: OPM standard code for education level
- **Valid Values**: 01-17 (OPM Education Level codes)
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Expected Missingness**: Yes - Self-reported; may be missing
- **Observed Avg Null %**: 0.19%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 94.7

#### flsa_category
- **Business Name**: FLSA Category
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Fair Labor Standards Act exemption status
- **Valid Values**: E (Exempt), N (Non-exempt)
- **Source**: FLSA; OPM FLSA guidance; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/flsa/
- **Code/Description Pair**: flsa_category_code (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### flsa_category_code
- **Business Name**: FLSA Category Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for FLSA category
- **Valid Values**: E, N
- **Source**: OPM FLSA codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/flsa/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### grade
- **Business Name**: Grade/Level
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Grade or level of the position (GS grade, SL/EX level, wage grade, etc.)
- **Valid Values**: GS-01 through GS-15, SL, EX, ES, WG/WL/WK/WP grades, ST, SQ, etc.
- **Source**: OPM Classification standards; 5 CFR Part 511; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/
- **Expected Missingness**: Yes - May be NULL for pay plans without grades (ES, SL, ST, AD)
- **Observed Avg Null %**: 0.12%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 93.3

#### length_of_service_years
- **Business Name**: Length of Service (Years)
- **Data Type**: DOUBLE
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Total creditable federal civilian service in years
- **Valid Values**: 0.0 to 50+ years (decimal)
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM Service Computation Date
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### locality_pay_area
- **Business Name**: Locality Pay Area Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Geographic area for GS locality pay adjustment
- **Valid Values**: OPM locality pay area names (e.g., 'Washington-Baltimore-Arlington, DC-MD-VA-WV-PA')
- **Source**: OPM Locality Pay Tables; 5 CFR Part 531
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/salaries-wages/
- **Code/Description Pair**: locality_pay_area_code (description)
- **Expected Missingness**: Yes - Only for GS employees in locality pay areas; NULL for overseas/SES/EX
- **Observed Avg Null %**: 46.31%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 58.4

#### locality_pay_area_code
- **Business Name**: Locality Pay Area Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Code identifying the locality pay area
- **Valid Values**: OPM locality pay area codes (2-3 characters, e.g., 'DC', 'NY', 'LA')
- **Source**: OPM Locality Pay Tables; 5 CFR Part 531
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/salaries-wages/
- **Expected Missingness**: Yes - Only for GS employees in locality pay areas
- **Observed Avg Null %**: 46.31%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 58.4

#### nsftp_indicator
- **Business Name**: Non-Federal Senior Technical Professional Indicator
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Indicator for non-federal senior technical professional positions
- **Valid Values**: Y (Yes), N (No)
- **Source**: OPM EHRI-SDM (rarely used field)
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/#url=Enterprise-Human-Resources-Integration-Statistical-Data-Mart
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### occupational_category
- **Business Name**: Occupational Category
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Broad occupational category (Professional, Administrative, Technical, Clerical, Other)
- **Valid Values**: PATCO categories: Professional, Administrative, Technical, Clerical, Other
- **Source**: OPM PATCO classification; Guide to Federal Workforce Data
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: occupational_category_code (description)
- **Observed Avg Null %**: 0.06%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 97.5
- **Notes**: Employment/Accessions: Near 0% null; Separations: 13.6% null, 39.4% for _code

#### occupational_category_code
- **Business Name**: Occupational Category Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Code for PATCO occupational category
- **Valid Values**: P (Professional), A (Administrative), T (Technical), C (Clerical), O (Other)
- **Source**: OPM PATCO classification; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.06%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 97.5

#### occupational_group
- **Business Name**: Occupational Group Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Occupational group title (collection of related series)
- **Valid Values**: OPM occupational group titles (e.g., 'Legal and Kindred', 'Information Technology')
- **Source**: OPM Handbook of Occupational Groups and Families
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/
- **Code/Description Pair**: occupational_group_code (description)
- **Observed Avg Null %**: 0.06%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 97.6

#### occupational_group_code
- **Business Name**: Occupational Group Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: 2-digit occupational group code
- **Valid Values**: 2-digit codes (e.g., 09=Legal, 15=IT, 02=HR, 18=Investigation)
- **Source**: OPM Handbook of Occupational Groups and Families
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/
- **Observed Avg Null %**: 0.06%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 97.6

#### occupational_series
- **Business Name**: Occupational Series Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: OPM occupational series title (e.g., 'General Attorney', 'Computer Scientist')
- **Valid Values**: Official OPM occupational series titles per Handbook of Occupational Groups
- **Source**: OPM Handbook of Occupational Groups and Families; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/
- **Code/Description Pair**: occupational_series_code (description)
- **Observed Avg Null %**: 0.06%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 97.6

#### occupational_series_code
- **Business Name**: Occupational Series Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: 4-digit OPM occupational series code
- **Valid Values**: 4-digit codes (e.g., 0905=General Attorney, 1550=Computer Science, 0201=HR Management)
- **Source**: OPM Handbook of Occupational Groups and Families; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/
- **Observed Avg Null %**: 0.06%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 97.6

#### pay_basis
- **Business Name**: Pay Basis
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Basis on which pay is computed (annual, hourly, daily, etc.)
- **Valid Values**: PA (Per Annum), PH (Per Hour), PD (Per Day), PW (Per Week), PM (Per Month), etc.
- **Source**: OPM Pay Basis codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Code/Description Pair**: pay_basis_code (description)
- **Observed Avg Null %**: 0.17%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 87.4
- **Notes**: Employment/Accessions: Near 0% null; Separations: 2.8% null (pay_basis), 4.0% null (pay_basis_code)

#### pay_basis_code
- **Business Name**: Pay Basis Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for pay basis
- **Valid Values**: PA, PH, PD, PW, PM, etc.
- **Source**: OPM Pay Basis codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Observed Avg Null %**: 0.17%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 87.4

#### pay_plan
- **Business Name**: Pay Plan
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Pay system covering the position
- **Valid Values**: GS (General Schedule), GL (GS Law Enforcement), ES (Senior Executive), SL (Senior Level), ST (Scientific/Professional), EX (Executive), WG/WL/WK/WP (Wage Grade), AD (Administratively Determined), VN (Veterans Health), VP (VHA Physician), etc.
- **Source**: OPM Pay Plans; 5 CFR Part 531; EHRI-SDM Pay Plan codes
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/pay-systems/
- **Code/Description Pair**: pay_plan_code (description)
- **Observed Avg Null %**: 0.03%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### pay_plan_code
- **Business Name**: Pay Plan Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for pay plan
- **Valid Values**: 2-4 character codes (GS, GL, ES, SL, ST, EX, WG, WL, WK, WP, AD, VN, VP, etc.)
- **Source**: OPM Pay Plan codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/pay-systems/
- **Observed Avg Null %**: 0.03%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### personnel_office_identifier_code
- **Business Name**: Personnel Office Identifier (POI) Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Code identifying the servicing personnel office
- **Valid Values**: 8-character POI codes per OPM
- **Source**: OPM Personnel Office Identifier list; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Expected Missingness**: Yes - May be missing for some agencies
- **Observed Avg Null %**: 46.92%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 57.8

#### position_occupied
- **Business Name**: Position Occupied
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Whether position is competitive service, excepted service, SES, SL/ST
- **Valid Values**: 1 (Competitive Service), 2 (Excepted Service), 3 (SES), 4 (SL/ST), etc.
- **Source**: 5 CFR Part 213; OPM Position Occupied codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/
- **Code/Description Pair**: position_occupied_code (description)
- **Observed Avg Null %**: 0.03%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 94.3

#### position_occupied_code
- **Business Name**: Position Occupied Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for position occupied
- **Valid Values**: 1, 2, 3, 4, etc.
- **Source**: OPM Position Occupied codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/
- **Observed Avg Null %**: 0.03%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 94.3

#### service_computation_date_leave
- **Business Name**: Service Computation Date (Leave)
- **Data Type**: TIMESTAMP
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Date used to calculate leave accrual rate (based on total creditable service)
- **Valid Values**: Date (YYYY-MM-DD); typically before hire date for prior service credit
- **Source**: 5 CFR Part 630; OPM Leave Administration
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/leave-administration/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### snapshot_yyyymm
- **Business Name**: Snapshot Year-Month
- **Data Type**: VARCHAR
- **Datasets**: Employment
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Combined year-month identifier for the data snapshot
- **Valid Values**: YYYYMM format (e.g., 202201, 202202, ..., 202608)
- **Source**: Dataset metadata (derived)
- **Reference**: N/A - Dataset field
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0
- **Notes**: Employment only: Snapshot identifier for the monthly employment cube

#### source_file
- **Business Name**: Source File
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: INFERRED_UNCERTAIN
- **Official Definition**: No official OPM definition found; inferred from column name: source_file
- **Valid Values**: Unknown (inferred)
- **Source**: INFERRED - NO OFFICIAL SOURCE FOUND
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### stem_occupation
- **Business Name**: STEM Occupation Indicator
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Whether the position is classified as a STEM occupation
- **Valid Values**: Y (Yes), N (No)
- **Source**: OPM STEM occupation list; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Code/Description Pair**: stem_occupation_type (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### stem_occupation_type
- **Business Name**: STEM Occupation Type
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Type of STEM occupation (Science, Technology, Engineering, Mathematics)
- **Valid Values**: Science, Technology, Engineering, Mathematics, Non-STEM
- **Source**: OPM STEM occupation classification
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### step_or_rate_type
- **Business Name**: Step or Rate Type
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Step within grade or rate type for wage employees
- **Valid Values**: Step 01-10 (GS), Rate types for wage (e.g., '2'=Step 2, 'A'=Special rate)
- **Source**: OPM Pay Administration; 5 CFR Part 531
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/pay-administration/
- **Code/Description Pair**: step_or_rate_type_code (description)
- **Expected Missingness**: Yes - Only for graded positions; NULL for ungraded
- **Observed Avg Null %**: 0.12%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 93.1

#### step_or_rate_type_code
- **Business Name**: Step or Rate Type Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Code for step or rate type
- **Valid Values**: 01-10 for GS steps; alphanumeric for wage rates
- **Source**: OPM Pay Administration; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/pay-administration/
- **Expected Missingness**: Yes - Only for graded positions
- **Observed Avg Null %**: 0.25%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 87.4

#### supervisory_status
- **Business Name**: Supervisory Status
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Supervisory/managerial status of the position
- **Valid Values**: 0 (Non-supervisory), 1 (Supervisor), 2 (Manager), 3 (Executive), 4 (Senior Leader), 5 (Other)
- **Source**: OPM Supervisory Status codes; 5 CFR Part 551; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/supervisory-positions/
- **Code/Description Pair**: supervisory_status_code (description)
- **Expected Missingness**: Yes - May have low missingness but NULL for non-supervisory
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### supervisory_status_code
- **Business Name**: Supervisory Status Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for supervisory status
- **Valid Values**: 0, 1, 2, 3, 4, 5
- **Source**: OPM Supervisory Status codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/supervisory-positions/
- **Expected Missingness**: Yes - May have low missingness but NULL for non-supervisory
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### tenure
- **Business Name**: Tenure
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Tenure group of the employee
- **Valid Values**: Permanent (1), Temporary (2), Indefinite (3), etc. per OPM tenure groups
- **Source**: 5 CFR Part 315; OPM Tenure Groups; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/tenure/
- **Code/Description Pair**: tenure_code (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### tenure_code
- **Business Name**: Tenure Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for tenure group
- **Valid Values**: 1 (Permanent), 2 (Temporary), 3 (Indefinite), etc.
- **Source**: OPM Tenure codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/tenure/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### veteran_indicator
- **Business Name**: Veteran Indicator
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Indicates whether the employee is a veteran
- **Valid Values**: Y (Yes), N (No), or OPM veteran status codes
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### work_schedule
- **Business Name**: Work Schedule
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Type of work schedule (full-time, part-time, intermittent, seasonal)
- **Valid Values**: F (Full-time), P (Part-time), I (Intermittent), S (Seasonal), etc.
- **Source**: 5 CFR Part 610; OPM Work Schedules; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/work-schedules/
- **Code/Description Pair**: work_schedule_code (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### work_schedule_code
- **Business Name**: Work Schedule Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for work schedule
- **Valid Values**: F, P, I, S, etc.
- **Source**: OPM Work Schedule codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/work-schedules/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

### Accessions (71 columns)

#### accession_category
- **Business Name**: Accession Category
- **Data Type**: VARCHAR
- **Datasets**: Accessions
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Type of accession (new hire, transfer, reinstatement, etc.)
- **Valid Values**: New Hire, Transfer, Reinstatement, Reemployment, Conversion, etc.
- **Source**: OPM Accessions definitions; EHRI-SDM Accession Category codes
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Code/Description Pair**: accession_category_code (description)
- **Expected Missingness**: Yes - Accessions dataset only; not in Employment/Separations
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0
- **Notes**: Accessions only: Type of accession action (new hire, transfer, reinstatement, conversion, etc.)

#### accession_category_code
- **Business Name**: Accession Category Code
- **Data Type**: VARCHAR
- **Datasets**: Accessions
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for accession category
- **Valid Values**: OPM accession category codes (e.g., 1=New Hire, 2=Transfer, 3=Reinstatement, etc.)
- **Source**: OPM Accession Category codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Expected Missingness**: Yes - Accessions dataset only
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0
- **Notes**: Accessions only: Code for accession_category

#### age_bracket
- **Business Name**: Age Bracket
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Age group of the employee in 10-year brackets (e.g., 20-29, 30-39, etc.)
- **Valid Values**: 10-year brackets: '20-29', '30-39', '40-49', '50-59', '60-69', '70-79', '80+'
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### agency
- **Business Name**: Agency Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Full name of the federal agency employing the individual
- **Valid Values**: Official agency names per OPM agency list
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM Agency codes
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: agency_code (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### agency_code
- **Business Name**: Agency Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: OPM standard 4-digit agency code (AGY/SUB-CD)
- **Valid Values**: 4-digit numeric codes (e.g., 1300=Commerce, 1400=Interior, 2000=Treasury, 3600=VA, 4700=GSA, 6800=EPA, 7000=DHS, 7500=HHS, 8000=NASA, 8600=HUD, 8900=Energy, 9100=Education, 9500=USDA, 9600=SSA, 9700=DOD)
- **Source**: OPM Agency/Subelement Code List; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### agency_subelement
- **Business Name**: Agency Subelement Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Organizational component within an agency (bureau, office, administration)
- **Valid Values**: Official subelement names per agency
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM Agency Subelement codes
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: agency_subelement_code (description)
- **Observed Avg Null %**: 0.02%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### agency_subelement_code
- **Business Name**: Agency Subelement Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: OPM standard 4-digit subelement code within agency
- **Valid Values**: 4-digit numeric codes specific to each agency
- **Source**: OPM Agency/Subelement Code List; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### annualized_adjusted_basic_pay
- **Business Name**: Annualized Adjusted Basic Pay
- **Data Type**: DOUBLE
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Basic pay annualized and adjusted for locality pay, excluding premium pay, overtime, awards
- **Valid Values**: Dollar amount (typically $20,000 - $200,000+ for GS/ES/SL/ST)
- **Source**: OPM EHRI-SDM; Guide to Federal Workforce Data
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Expected Missingness**: Yes - High missingness expected for non-GS pay plans (wage, SES, etc.)
- **Observed Avg Null %**: 46.21%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.1
- **Notes**: Accessions: DOUBLE type (allows decimals); Employment/Separations use BIGINT

#### appointment_not_to_exceed_date
- **Business Name**: Appointment Not-To-Exceed Date
- **Data Type**: TIMESTAMP
- **Datasets**: Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Date on which a temporary/term appointment expires
- **Valid Values**: Date (YYYY-MM-DD); NULL for permanent appointments
- **Source**: 5 CFR Part 316; OPM Temporary/Term Appointments; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/appointment-types/temporary-appointments/
- **Expected Missingness**: Yes - Only applies to temporary/term appointments; NULL for permanent
- **Observed Avg Null %**: 73.78%
- **Missingness Category**: Extreme (50-75%)
- **Quality Score**: 47.6
- **Notes**: Accessions & Separations: NTE date for temporary/term appointments

#### appointment_type
- **Business Name**: Appointment Type
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Type of appointment (career, career-conditional, temporary, term, etc.)
- **Valid Values**: Career, Career-Conditional, Temporary, Term, Emergency, Schedule A/B/C/D, SES, SL/ST, etc.
- **Source**: 5 CFR Part 315; OPM Appointment Types; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/appointment-types/
- **Code/Description Pair**: appointment_type_code (description)
- **Observed Avg Null %**: 0.10%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 79.9

#### appointment_type_code
- **Business Name**: Appointment Type Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for appointment type
- **Valid Values**: OPM appointment type codes (e.g., 1=Career, 2=Career-Conditional, 3=Temp, 4=Term, etc.)
- **Source**: OPM Appointment Type codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/appointment-types/
- **Observed Avg Null %**: 0.10%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 79.9

#### bargaining_unit
- **Business Name**: Bargaining Unit Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Name of the labor union bargaining unit covering the position
- **Valid Values**: Official bargaining unit names (e.g., 'AFGE Local 12', 'NTEU Chapter 200', 'None')
- **Source**: OPM Labor Relations; EHRI-SDM Bargaining Unit codes
- **Reference**: https://www.opm.gov/policy-data-oversight/labor-management-relations/
- **Code/Description Pair**: bargaining_unit_code (description)
- **Expected Missingness**: Yes - Only for bargaining unit positions; NULL for non-covered
- **Observed Avg Null %**: 45.84%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.4

#### bargaining_unit_code
- **Business Name**: Bargaining Unit Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for bargaining unit
- **Valid Values**: OPM bargaining unit codes (4-digit)
- **Source**: OPM Bargaining Unit codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/labor-management-relations/
- **Expected Missingness**: Yes - Only for bargaining unit positions
- **Observed Avg Null %**: 45.84%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.4

#### bargaining_unit_status
- **Business Name**: Bargaining Unit Status
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Status of position relative to bargaining unit
- **Valid Values**: 1 (Covered), 2 (Not covered - exempt), 3 (Not covered - other), 4 (Not eligible)
- **Source**: OPM Labor Relations; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/labor-management-relations/
- **Expected Missingness**: Yes - Only for bargaining unit positions
- **Observed Avg Null %**: 45.82%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.4

#### cfo_act_agency_indicator
- **Business Name**: CFO Act Agency Indicator
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Indicates whether the agency is covered by the Chief Financial Officers Act
- **Valid Values**: Y (Yes), N (No)
- **Source**: CFO Act of 1990; OPM reporting guidance
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### consolidated_statistical_area
- **Business Name**: Consolidated Statistical Area (CSA) Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Combined Statistical Area name (multiple adjacent CBSAs)
- **Valid Values**: OMB CSA titles
- **Source**: OMB CSA delineation; OPM EHRI-SDM
- **Reference**: https://www.whitehouse.gov/omb/information-for-agencies/bulletins/
- **Code/Description Pair**: consolidated_statistical_area_code (description)
- **Expected Missingness**: Yes - Only for locations within a CSA; NULL for non-CSA areas
- **Observed Avg Null %**: 52.66%
- **Missingness Category**: Extreme (50-75%)
- **Quality Score**: 46.6

#### consolidated_statistical_area_code
- **Business Name**: Consolidated Statistical Area (CSA) Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: 3-digit CSA code per OMB
- **Valid Values**: 3-digit numeric CSA codes
- **Source**: OMB CSA delineation; OPM EHRI-SDM
- **Reference**: https://www.whitehouse.gov/omb/information-for-agencies/bulletins/
- **Expected Missingness**: Yes - Only for locations within a CSA
- **Observed Avg Null %**: 59.21%
- **Missingness Category**: Extreme (50-75%)
- **Quality Score**: 48.0

#### core_based_statistical_area
- **Business Name**: Core Based Statistical Area (CBSA) Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Metropolitan or micropolitan statistical area name per OMB delineation
- **Valid Values**: OMB CBSA titles (e.g., 'Washington-Arlington-Alexandria, DC-VA-MD-WV')
- **Source**: OMB Bulletin; OPM EHRI-SDM CBSA codes
- **Reference**: https://www.whitehouse.gov/omb/information-for-agencies/bulletins/
- **Code/Description Pair**: core_based_statistical_area_code (description)
- **Expected Missingness**: Yes - Only for locations within a CBSA; NULL for non-CBSA areas
- **Observed Avg Null %**: 49.34%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 47.8

#### core_based_statistical_area_code
- **Business Name**: Core Based Statistical Area (CBSA) Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: 5-digit CBSA code per OMB
- **Valid Values**: 5-digit numeric CBSA codes (e.g., 47900=Washington-Arlington-Alexandria)
- **Source**: OMB CBSA delineation; OPM EHRI-SDM
- **Reference**: https://www.whitehouse.gov/omb/information-for-agencies/bulletins/
- **Expected Missingness**: Yes - Only for locations within a CBSA
- **Observed Avg Null %**: 49.30%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 47.8

#### count
- **Business Name**: Record Count / Weight
- **Data Type**: BIGINT
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Number of employees represented by this record (typically 1 for microdata, weight for aggregated)
- **Valid Values**: Positive integer (usually 1)
- **Source**: Dataset metadata (derived weight field)
- **Reference**: N/A - Dataset field
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### data_month
- **Business Name**: Data Month
- **Data Type**: BIGINT
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Calendar month of the data snapshot (1-12)
- **Valid Values**: 1-12
- **Source**: Dataset metadata (derived)
- **Reference**: N/A - Dataset field
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### data_year
- **Business Name**: Data Year
- **Data Type**: BIGINT
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Calendar year of the data snapshot
- **Valid Values**: 2022, 2023, 2024, 2025, 2026
- **Source**: Dataset metadata (derived)
- **Reference**: N/A - Dataset field
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### department
- **Business Name**: Department Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Cabinet-level department or independent agency
- **Valid Values**: Official department names (e.g., Department of Defense, Department of Veterans Affairs, etc.)
- **Source**: OPM Guide to Federal Workforce Data
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: department_code (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### department_code
- **Business Name**: Department Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Code identifying the cabinet-level department
- **Valid Values**: Standard department codes
- **Source**: OPM Guide to Federal Workforce Data (derived from agency_code)
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### duty_station_city
- **Business Name**: Duty Station City
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: City name of the employee's duty station
- **Valid Values**: City names per GNIS/OPM duty station list
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: duty_station_code (description)
- **Expected Missingness**: Yes - May be NULL for overseas or non-standard locations
- **Observed Avg Null %**: 45.71%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.6

#### duty_station_code
- **Business Name**: Duty Station Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: OPM standard duty station code (city/county/state combination)
- **Valid Values**: OPM duty station codes (5-digit: state FIPS + city code)
- **Source**: OPM Duty Station Master File; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Expected Missingness**: Yes - May be NULL for overseas or non-standard locations
- **Observed Avg Null %**: 45.35%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.9

#### duty_station_country
- **Business Name**: Duty Station Country
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Country name for overseas duty stations
- **Valid Values**: Country names (e.g., Germany, Japan, Korea, United States)
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: duty_station_country_code (description)
- **Observed Avg Null %**: 45.36%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.9

#### duty_station_country_code
- **Business Name**: Duty Station Country Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: ISO 3166-1 alpha-2 or alpha-3 country code
- **Valid Values**: ISO country codes (US, DE, JP, KR, etc.)
- **Source**: ISO 3166; OPM EHRI-SDM
- **Reference**: https://www.iso.org/iso-3166-country-codes.html
- **Observed Avg Null %**: 45.36%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.9

#### duty_station_county
- **Business Name**: Duty Station County
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: County name of the employee's duty station
- **Valid Values**: County names per FIPS/OPM
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: duty_station_county_code (description)
- **Expected Missingness**: Yes - Only for US locations; NULL for overseas
- **Observed Avg Null %**: 46.05%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.2

#### duty_station_county_code
- **Business Name**: Duty Station County Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: FIPS county code (3-digit) within state
- **Valid Values**: FIPS 6-4 county codes (001-999 within each state)
- **Source**: FIPS 6-4; OPM EHRI-SDM
- **Reference**: https://www.census.gov/library/reference/code-lists/ansi.html
- **Expected Missingness**: Yes - Only for US locations
- **Observed Avg Null %**: 46.05%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.2

#### duty_station_state
- **Business Name**: Duty Station State
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Full name of the state/territory where the employee's duty station is located
- **Valid Values**: US states, DC, territories (PR, VI, GU, AS, MP), foreign countries
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM Duty Station codes
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: duty_station_state_country_territory_code (description)
- **Observed Avg Null %**: 45.35%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.9

#### duty_station_state_abbreviation
- **Business Name**: Duty Station State Abbreviation
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard 2-letter state/territory abbreviation
- **Valid Values**: Standard USPS abbreviations (e.g., VA, MD, DC, CA, TX)
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 45.35%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.9

#### duty_station_state_country_territory_code
- **Business Name**: Duty Station State/Country/Territory Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Combined code for state/country/territory
- **Valid Values**: State FIPS or country codes
- **Source**: OPM EHRI-SDM (derived)
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/#url=Enterprise-Human-Resources-Integration-Statistical-Data-Mart
- **Observed Avg Null %**: 45.35%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.9

#### education_level
- **Business Name**: Education Level
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Highest level of education completed by the employee
- **Valid Values**: OPM education codes: 01-17 (No formal education through Doctorate)
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM Education Level codes
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: education_level_code (description)
- **Expected Missingness**: Yes - Self-reported; may be missing
- **Observed Avg Null %**: 0.11%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 79.9

#### education_level_bracket
- **Business Name**: Education Level Bracket
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Broad grouping of education levels for reporting
- **Valid Values**: Less than HS, HS/GED, Some College, Bachelor's, Master's, Doctorate
- **Source**: OPM Guide to Federal Workforce Data (derived from education_level)
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### education_level_code
- **Business Name**: Education Level Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: OPM standard code for education level
- **Valid Values**: 01-17 (OPM Education Level codes)
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Expected Missingness**: Yes - Self-reported; may be missing
- **Observed Avg Null %**: 1.63%
- **Missingness Category**: Low (1-5%)
- **Quality Score**: 78.4

#### flsa_category
- **Business Name**: FLSA Category
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Fair Labor Standards Act exemption status
- **Valid Values**: E (Exempt), N (Non-exempt)
- **Source**: FLSA; OPM FLSA guidance; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/flsa/
- **Code/Description Pair**: flsa_category_code (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### flsa_category_code
- **Business Name**: FLSA Category Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for FLSA category
- **Valid Values**: E, N
- **Source**: OPM FLSA codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/flsa/
- **Observed Avg Null %**: 0.11%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 85.6

#### grade
- **Business Name**: Grade/Level
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Grade or level of the position (GS grade, SL/EX level, wage grade, etc.)
- **Valid Values**: GS-01 through GS-15, SL, EX, ES, WG/WL/WK/WP grades, ST, SQ, etc.
- **Source**: OPM Classification standards; 5 CFR Part 511; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/
- **Expected Missingness**: Yes - May be NULL for pay plans without grades (ES, SL, ST, AD)
- **Observed Avg Null %**: 0.11%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 87.3

#### length_of_service_years
- **Business Name**: Length of Service (Years)
- **Data Type**: DOUBLE
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Total creditable federal civilian service in years
- **Valid Values**: 0.0 to 50+ years (decimal)
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM Service Computation Date
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.90%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 79.1

#### locality_pay_area
- **Business Name**: Locality Pay Area Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Geographic area for GS locality pay adjustment
- **Valid Values**: OPM locality pay area names (e.g., 'Washington-Baltimore-Arlington, DC-MD-VA-WV-PA')
- **Source**: OPM Locality Pay Tables; 5 CFR Part 531
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/salaries-wages/
- **Code/Description Pair**: locality_pay_area_code (description)
- **Expected Missingness**: Yes - Only for GS employees in locality pay areas; NULL for overseas/SES/EX
- **Observed Avg Null %**: 45.35%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.9

#### locality_pay_area_code
- **Business Name**: Locality Pay Area Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Code identifying the locality pay area
- **Valid Values**: OPM locality pay area codes (2-3 characters, e.g., 'DC', 'NY', 'LA')
- **Source**: OPM Locality Pay Tables; 5 CFR Part 531
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/salaries-wages/
- **Expected Missingness**: Yes - Only for GS employees in locality pay areas
- **Observed Avg Null %**: 45.34%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.9

#### nsftp_indicator
- **Business Name**: Non-Federal Senior Technical Professional Indicator
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Indicator for non-federal senior technical professional positions
- **Valid Values**: Y (Yes), N (No)
- **Source**: OPM EHRI-SDM (rarely used field)
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/#url=Enterprise-Human-Resources-Integration-Statistical-Data-Mart
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### occupational_category
- **Business Name**: Occupational Category
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Broad occupational category (Professional, Administrative, Technical, Clerical, Other)
- **Valid Values**: PATCO categories: Professional, Administrative, Technical, Clerical, Other
- **Source**: OPM PATCO classification; Guide to Federal Workforce Data
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: occupational_category_code (description)
- **Observed Avg Null %**: 0.11%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 88.9
- **Notes**: Accessions: Near 0% null

#### occupational_category_code
- **Business Name**: Occupational Category Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Code for PATCO occupational category
- **Valid Values**: P (Professional), A (Administrative), T (Technical), C (Clerical), O (Other)
- **Source**: OPM PATCO classification; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.11%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 88.7

#### occupational_group
- **Business Name**: Occupational Group Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Occupational group title (collection of related series)
- **Valid Values**: OPM occupational group titles (e.g., 'Legal and Kindred', 'Information Technology')
- **Source**: OPM Handbook of Occupational Groups and Families
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/
- **Code/Description Pair**: occupational_group_code (description)
- **Observed Avg Null %**: 0.11%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 88.9

#### occupational_group_code
- **Business Name**: Occupational Group Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: 2-digit occupational group code
- **Valid Values**: 2-digit codes (e.g., 09=Legal, 15=IT, 02=HR, 18=Investigation)
- **Source**: OPM Handbook of Occupational Groups and Families
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/
- **Observed Avg Null %**: 0.11%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 88.9

#### occupational_series
- **Business Name**: Occupational Series Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: OPM occupational series title (e.g., 'General Attorney', 'Computer Scientist')
- **Valid Values**: Official OPM occupational series titles per Handbook of Occupational Groups
- **Source**: OPM Handbook of Occupational Groups and Families; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/
- **Code/Description Pair**: occupational_series_code (description)
- **Observed Avg Null %**: 0.11%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 88.9

#### occupational_series_code
- **Business Name**: Occupational Series Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: 4-digit OPM occupational series code
- **Valid Values**: 4-digit codes (e.g., 0905=General Attorney, 1550=Computer Science, 0201=HR Management)
- **Source**: OPM Handbook of Occupational Groups and Families; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/
- **Observed Avg Null %**: 0.11%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 88.7

#### pathways_group
- **Business Name**: Pathways Program Group
- **Data Type**: VARCHAR
- **Datasets**: Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Pathways Programs participant group (Internship, Recent Graduates, PMF)
- **Valid Values**: Internship Program, Recent Graduates Program, Presidential Management Fellows (PMF)
- **Source**: OPM Pathways Programs; 5 CFR Part 362; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/students-recent-graduates/
- **Expected Missingness**: Yes - Only applies to Pathways program participants; NULL otherwise
- **Observed Avg Null %**: 96.99%
- **Missingness Category**: Empty (90-100%)
- **Quality Score**: 49.4
- **Notes**: Accessions & Separations: Pathways program participation

#### pay_basis
- **Business Name**: Pay Basis
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Basis on which pay is computed (annual, hourly, daily, etc.)
- **Valid Values**: PA (Per Annum), PH (Per Hour), PD (Per Day), PW (Per Week), PM (Per Month), etc.
- **Source**: OPM Pay Basis codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Code/Description Pair**: pay_basis_code (description)
- **Observed Avg Null %**: 0.18%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 79.8
- **Notes**: Accessions: Near 0% null

#### pay_basis_code
- **Business Name**: Pay Basis Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for pay basis
- **Valid Values**: PA, PH, PD, PW, PM, etc.
- **Source**: OPM Pay Basis codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Observed Avg Null %**: 0.18%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 79.8

#### pay_plan
- **Business Name**: Pay Plan
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Pay system covering the position
- **Valid Values**: GS (General Schedule), GL (GS Law Enforcement), ES (Senior Executive), SL (Senior Level), ST (Scientific/Professional), EX (Executive), WG/WL/WK/WP (Wage Grade), AD (Administratively Determined), VN (Veterans Health), VP (VHA Physician), etc.
- **Source**: OPM Pay Plans; 5 CFR Part 531; EHRI-SDM Pay Plan codes
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/pay-systems/
- **Code/Description Pair**: pay_plan_code (description)
- **Observed Avg Null %**: 0.04%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### pay_plan_code
- **Business Name**: Pay Plan Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for pay plan
- **Valid Values**: 2-4 character codes (GS, GL, ES, SL, ST, EX, WG, WL, WK, WP, AD, VN, VP, etc.)
- **Source**: OPM Pay Plan codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/pay-systems/
- **Observed Avg Null %**: 0.04%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### personnel_action_effective_date_yyyymm
- **Business Name**: Personnel Action Effective Date (YYYYMM)
- **Data Type**: VARCHAR
- **Datasets**: Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Effective date of the personnel action in YYYYMM format
- **Valid Values**: YYYYMM format (e.g., 202201, 202202)
- **Source**: OPM EHRI-SDM Personnel Action Effective Date
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/#url=Enterprise-Human-Resources-Integration-Statistical-Data-Mart
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### personnel_office_identifier_code
- **Business Name**: Personnel Office Identifier (POI) Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Code identifying the servicing personnel office
- **Valid Values**: 8-character POI codes per OPM
- **Source**: OPM Personnel Office Identifier list; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Expected Missingness**: Yes - May be missing for some agencies
- **Observed Avg Null %**: 45.83%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 50.4

#### position_occupied
- **Business Name**: Position Occupied
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Whether position is competitive service, excepted service, SES, SL/ST
- **Valid Values**: 1 (Competitive Service), 2 (Excepted Service), 3 (SES), 4 (SL/ST), etc.
- **Source**: 5 CFR Part 213; OPM Position Occupied codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/
- **Code/Description Pair**: position_occupied_code (description)
- **Observed Avg Null %**: 0.02%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### position_occupied_code
- **Business Name**: Position Occupied Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for position occupied
- **Valid Values**: 1, 2, 3, 4, etc.
- **Source**: OPM Position Occupied codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/
- **Observed Avg Null %**: 0.02%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### service_computation_date_leave
- **Business Name**: Service Computation Date (Leave)
- **Data Type**: TIMESTAMP
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Date used to calculate leave accrual rate (based on total creditable service)
- **Valid Values**: Date (YYYY-MM-DD); typically before hire date for prior service credit
- **Source**: 5 CFR Part 630; OPM Leave Administration
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/leave-administration/
- **Observed Avg Null %**: 0.04%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### source_file
- **Business Name**: Source File
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: INFERRED_UNCERTAIN
- **Official Definition**: No official OPM definition found; inferred from column name: source_file
- **Valid Values**: Unknown (inferred)
- **Source**: INFERRED - NO OFFICIAL SOURCE FOUND
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### stem_occupation
- **Business Name**: STEM Occupation Indicator
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Whether the position is classified as a STEM occupation
- **Valid Values**: Y (Yes), N (No)
- **Source**: OPM STEM occupation list; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Code/Description Pair**: stem_occupation_type (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### stem_occupation_type
- **Business Name**: STEM Occupation Type
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Type of STEM occupation (Science, Technology, Engineering, Mathematics)
- **Valid Values**: Science, Technology, Engineering, Mathematics, Non-STEM
- **Source**: OPM STEM occupation classification
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### step_or_rate_type
- **Business Name**: Step or Rate Type
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Step within grade or rate type for wage employees
- **Valid Values**: Step 01-10 (GS), Rate types for wage (e.g., '2'=Step 2, 'A'=Special rate)
- **Source**: OPM Pay Administration; 5 CFR Part 531
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/pay-administration/
- **Code/Description Pair**: step_or_rate_type_code (description)
- **Expected Missingness**: Yes - Only for graded positions; NULL for ungraded
- **Observed Avg Null %**: 0.13%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 89.3

#### step_or_rate_type_code
- **Business Name**: Step or Rate Type Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Code for step or rate type
- **Valid Values**: 01-10 for GS steps; alphanumeric for wage rates
- **Source**: OPM Pay Administration; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/pay-administration/
- **Expected Missingness**: Yes - Only for graded positions
- **Observed Avg Null %**: 0.13%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 89.3

#### supervisory_status
- **Business Name**: Supervisory Status
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Supervisory/managerial status of the position
- **Valid Values**: 0 (Non-supervisory), 1 (Supervisor), 2 (Manager), 3 (Executive), 4 (Senior Leader), 5 (Other)
- **Source**: OPM Supervisory Status codes; 5 CFR Part 551; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/supervisory-positions/
- **Code/Description Pair**: supervisory_status_code (description)
- **Expected Missingness**: Yes - May have low missingness but NULL for non-supervisory
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### supervisory_status_code
- **Business Name**: Supervisory Status Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for supervisory status
- **Valid Values**: 0, 1, 2, 3, 4, 5
- **Source**: OPM Supervisory Status codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/supervisory-positions/
- **Expected Missingness**: Yes - May have low missingness but NULL for non-supervisory
- **Observed Avg Null %**: 0.01%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### tenure
- **Business Name**: Tenure
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Tenure group of the employee
- **Valid Values**: Permanent (1), Temporary (2), Indefinite (3), etc. per OPM tenure groups
- **Source**: 5 CFR Part 315; OPM Tenure Groups; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/tenure/
- **Code/Description Pair**: tenure_code (description)
- **Observed Avg Null %**: 0.12%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 79.9

#### tenure_code
- **Business Name**: Tenure Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for tenure group
- **Valid Values**: 1 (Permanent), 2 (Temporary), 3 (Indefinite), etc.
- **Source**: OPM Tenure codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/tenure/
- **Observed Avg Null %**: 0.12%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 79.9

#### veteran_indicator
- **Business Name**: Veteran Indicator
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Indicates whether the employee is a veteran
- **Valid Values**: Y (Yes), N (No), or OPM veteran status codes
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### work_schedule
- **Business Name**: Work Schedule
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Type of work schedule (full-time, part-time, intermittent, seasonal)
- **Valid Values**: F (Full-time), P (Part-time), I (Intermittent), S (Seasonal), etc.
- **Source**: 5 CFR Part 610; OPM Work Schedules; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/work-schedules/
- **Code/Description Pair**: work_schedule_code (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### work_schedule_code
- **Business Name**: Work Schedule Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for work schedule
- **Valid Values**: F, P, I, S, etc.
- **Source**: OPM Work Schedule codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/work-schedules/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

### Separations (72 columns)

#### age_bracket
- **Business Name**: Age Bracket
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Age group of the employee in 10-year brackets (e.g., 20-29, 30-39, etc.)
- **Valid Values**: 10-year brackets: '20-29', '30-39', '40-49', '50-59', '60-69', '70-79', '80+'
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### agency
- **Business Name**: Agency Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Full name of the federal agency employing the individual
- **Valid Values**: Official agency names per OPM agency list
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM Agency codes
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: agency_code (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### agency_code
- **Business Name**: Agency Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: OPM standard 4-digit agency code (AGY/SUB-CD)
- **Valid Values**: 4-digit numeric codes (e.g., 1300=Commerce, 1400=Interior, 2000=Treasury, 3600=VA, 4700=GSA, 6800=EPA, 7000=DHS, 7500=HHS, 8000=NASA, 8600=HUD, 8900=Energy, 9100=Education, 9500=USDA, 9600=SSA, 9700=DOD)
- **Source**: OPM Agency/Subelement Code List; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### agency_subelement
- **Business Name**: Agency Subelement Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Organizational component within an agency (bureau, office, administration)
- **Valid Values**: Official subelement names per agency
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM Agency Subelement codes
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: agency_subelement_code (description)
- **Observed Avg Null %**: 0.01%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### agency_subelement_code
- **Business Name**: Agency Subelement Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: OPM standard 4-digit subelement code within agency
- **Valid Values**: 4-digit numeric codes specific to each agency
- **Source**: OPM Agency/Subelement Code List; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### annualized_adjusted_basic_pay
- **Business Name**: Annualized Adjusted Basic Pay
- **Data Type**: BIGINT
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Basic pay annualized and adjusted for locality pay, excluding premium pay, overtime, awards
- **Valid Values**: Dollar amount (typically $20,000 - $200,000+ for GS/ES/SL/ST)
- **Source**: OPM EHRI-SDM; Guide to Federal Workforce Data
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Expected Missingness**: Yes - High missingness expected for non-GS pay plans (wage, SES, etc.)
- **Observed Avg Null %**: 45.65%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 51.0
- **Notes**: Separations: BIGINT (dollars)

#### appointment_not_to_exceed_date
- **Business Name**: Appointment Not-To-Exceed Date
- **Data Type**: TIMESTAMP
- **Datasets**: Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Date on which a temporary/term appointment expires
- **Valid Values**: Date (YYYY-MM-DD); NULL for permanent appointments
- **Source**: 5 CFR Part 316; OPM Temporary/Term Appointments; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/appointment-types/temporary-appointments/
- **Expected Missingness**: Yes - Only applies to temporary/term appointments; NULL for permanent
- **Observed Avg Null %**: 80.83%
- **Missingness Category**: Nearly Empty (75-90%)
- **Quality Score**: 43.4

#### appointment_type
- **Business Name**: Appointment Type
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Type of appointment (career, career-conditional, temporary, term, etc.)
- **Valid Values**: Career, Career-Conditional, Temporary, Term, Emergency, Schedule A/B/C/D, SES, SL/ST, etc.
- **Source**: 5 CFR Part 315; OPM Appointment Types; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/appointment-types/
- **Code/Description Pair**: appointment_type_code (description)
- **Observed Avg Null %**: 0.04%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 83.4

#### appointment_type_code
- **Business Name**: Appointment Type Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for appointment type
- **Valid Values**: OPM appointment type codes (e.g., 1=Career, 2=Career-Conditional, 3=Temp, 4=Term, etc.)
- **Source**: OPM Appointment Type codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/appointment-types/
- **Observed Avg Null %**: 0.04%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 83.4

#### bargaining_unit
- **Business Name**: Bargaining Unit Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Name of the labor union bargaining unit covering the position
- **Valid Values**: Official bargaining unit names (e.g., 'AFGE Local 12', 'NTEU Chapter 200', 'None')
- **Source**: OPM Labor Relations; EHRI-SDM Bargaining Unit codes
- **Reference**: https://www.opm.gov/policy-data-oversight/labor-management-relations/
- **Code/Description Pair**: bargaining_unit_code (description)
- **Expected Missingness**: Yes - Only for bargaining unit positions; NULL for non-covered
- **Observed Avg Null %**: 44.43%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 52.7

#### bargaining_unit_code
- **Business Name**: Bargaining Unit Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for bargaining unit
- **Valid Values**: OPM bargaining unit codes (4-digit)
- **Source**: OPM Bargaining Unit codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/labor-management-relations/
- **Expected Missingness**: Yes - Only for bargaining unit positions
- **Observed Avg Null %**: 44.43%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 52.7

#### bargaining_unit_status
- **Business Name**: Bargaining Unit Status
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Status of position relative to bargaining unit
- **Valid Values**: 1 (Covered), 2 (Not covered - exempt), 3 (Not covered - other), 4 (Not eligible)
- **Source**: OPM Labor Relations; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/labor-management-relations/
- **Expected Missingness**: Yes - Only for bargaining unit positions
- **Observed Avg Null %**: 44.38%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 52.7

#### cfo_act_agency_indicator
- **Business Name**: CFO Act Agency Indicator
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Indicates whether the agency is covered by the Chief Financial Officers Act
- **Valid Values**: Y (Yes), N (No)
- **Source**: CFO Act of 1990; OPM reporting guidance
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### consolidated_statistical_area
- **Business Name**: Consolidated Statistical Area (CSA) Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Combined Statistical Area name (multiple adjacent CBSAs)
- **Valid Values**: OMB CSA titles
- **Source**: OMB CSA delineation; OPM EHRI-SDM
- **Reference**: https://www.whitehouse.gov/omb/information-for-agencies/bulletins/
- **Code/Description Pair**: consolidated_statistical_area_code (description)
- **Expected Missingness**: Yes - Only for locations within a CSA; NULL for non-CSA areas
- **Observed Avg Null %**: 50.61%
- **Missingness Category**: Extreme (50-75%)
- **Quality Score**: 45.6

#### consolidated_statistical_area_code
- **Business Name**: Consolidated Statistical Area (CSA) Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: 3-digit CSA code per OMB
- **Valid Values**: 3-digit numeric CSA codes
- **Source**: OMB CSA delineation; OPM EHRI-SDM
- **Reference**: https://www.whitehouse.gov/omb/information-for-agencies/bulletins/
- **Expected Missingness**: Yes - Only for locations within a CSA
- **Observed Avg Null %**: 56.72%
- **Missingness Category**: Extreme (50-75%)
- **Quality Score**: 47.8

#### core_based_statistical_area
- **Business Name**: Core Based Statistical Area (CBSA) Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Metropolitan or micropolitan statistical area name per OMB delineation
- **Valid Values**: OMB CBSA titles (e.g., 'Washington-Arlington-Alexandria, DC-VA-MD-WV')
- **Source**: OMB Bulletin; OPM EHRI-SDM CBSA codes
- **Reference**: https://www.whitehouse.gov/omb/information-for-agencies/bulletins/
- **Code/Description Pair**: core_based_statistical_area_code (description)
- **Expected Missingness**: Yes - Only for locations within a CBSA; NULL for non-CBSA areas
- **Observed Avg Null %**: 47.57%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 49.8

#### core_based_statistical_area_code
- **Business Name**: Core Based Statistical Area (CBSA) Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: 5-digit CBSA code per OMB
- **Valid Values**: 5-digit numeric CBSA codes (e.g., 47900=Washington-Arlington-Alexandria)
- **Source**: OMB CBSA delineation; OPM EHRI-SDM
- **Reference**: https://www.whitehouse.gov/omb/information-for-agencies/bulletins/
- **Expected Missingness**: Yes - Only for locations within a CBSA
- **Observed Avg Null %**: 47.54%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 49.8

#### count
- **Business Name**: Record Count / Weight
- **Data Type**: BIGINT
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Number of employees represented by this record (typically 1 for microdata, weight for aggregated)
- **Valid Values**: Positive integer (usually 1)
- **Source**: Dataset metadata (derived weight field)
- **Reference**: N/A - Dataset field
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### data_month
- **Business Name**: Data Month
- **Data Type**: BIGINT
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Calendar month of the data snapshot (1-12)
- **Valid Values**: 1-12
- **Source**: Dataset metadata (derived)
- **Reference**: N/A - Dataset field
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### data_year
- **Business Name**: Data Year
- **Data Type**: BIGINT
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Calendar year of the data snapshot
- **Valid Values**: 2022, 2023, 2024, 2025, 2026
- **Source**: Dataset metadata (derived)
- **Reference**: N/A - Dataset field
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### department
- **Business Name**: Department Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Cabinet-level department or independent agency
- **Valid Values**: Official department names (e.g., Department of Defense, Department of Veterans Affairs, etc.)
- **Source**: OPM Guide to Federal Workforce Data
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: department_code (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### department_code
- **Business Name**: Department Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Code identifying the cabinet-level department
- **Valid Values**: Standard department codes
- **Source**: OPM Guide to Federal Workforce Data (derived from agency_code)
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### drp_indicator
- **Business Name**: Discontinued Service Retirement (DSR) / DRP Indicator
- **Data Type**: VARCHAR
- **Datasets**: Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Indicates if separation involved Discontinued Service Retirement or similar provision
- **Valid Values**: Y (Yes), N (No)
- **Source**: OPM Retirement Services; EHRI-SDM
- **Reference**: https://www.opm.gov/retirement-services/
- **Expected Missingness**: Yes - Separations dataset only; only for DSR cases
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0
- **Notes**: Separations only: Discontinued Service Retirement indicator

#### duty_station_city
- **Business Name**: Duty Station City
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: City name of the employee's duty station
- **Valid Values**: City names per GNIS/OPM duty station list
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: duty_station_code (description)
- **Expected Missingness**: Yes - May be NULL for overseas or non-standard locations
- **Observed Avg Null %**: 44.25%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 52.9

#### duty_station_code
- **Business Name**: Duty Station Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: OPM standard duty station code (city/county/state combination)
- **Valid Values**: OPM duty station codes (5-digit: state FIPS + city code)
- **Source**: OPM Duty Station Master File; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Expected Missingness**: Yes - May be NULL for overseas or non-standard locations
- **Observed Avg Null %**: 43.91%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 53.2

#### duty_station_country
- **Business Name**: Duty Station Country
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Country name for overseas duty stations
- **Valid Values**: Country names (e.g., Germany, Japan, Korea, United States)
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: duty_station_country_code (description)
- **Observed Avg Null %**: 43.92%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 53.2

#### duty_station_country_code
- **Business Name**: Duty Station Country Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: ISO 3166-1 alpha-2 or alpha-3 country code
- **Valid Values**: ISO country codes (US, DE, JP, KR, etc.)
- **Source**: ISO 3166; OPM EHRI-SDM
- **Reference**: https://www.iso.org/iso-3166-country-codes.html
- **Observed Avg Null %**: 43.92%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 53.2

#### duty_station_county
- **Business Name**: Duty Station County
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: County name of the employee's duty station
- **Valid Values**: County names per FIPS/OPM
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: duty_station_county_code (description)
- **Expected Missingness**: Yes - Only for US locations; NULL for overseas
- **Observed Avg Null %**: 44.57%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 52.6

#### duty_station_county_code
- **Business Name**: Duty Station County Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: FIPS county code (3-digit) within state
- **Valid Values**: FIPS 6-4 county codes (001-999 within each state)
- **Source**: FIPS 6-4; OPM EHRI-SDM
- **Reference**: https://www.census.gov/library/reference/code-lists/ansi.html
- **Expected Missingness**: Yes - Only for US locations
- **Observed Avg Null %**: 44.57%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 52.6

#### duty_station_state
- **Business Name**: Duty Station State
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Full name of the state/territory where the employee's duty station is located
- **Valid Values**: US states, DC, territories (PR, VI, GU, AS, MP), foreign countries
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM Duty Station codes
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: duty_station_state_country_territory_code (description)
- **Observed Avg Null %**: 43.92%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 53.2

#### duty_station_state_abbreviation
- **Business Name**: Duty Station State Abbreviation
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard 2-letter state/territory abbreviation
- **Valid Values**: Standard USPS abbreviations (e.g., VA, MD, DC, CA, TX)
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 43.92%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 53.2

#### duty_station_state_country_territory_code
- **Business Name**: Duty Station State/Country/Territory Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Combined code for state/country/territory
- **Valid Values**: State FIPS or country codes
- **Source**: OPM EHRI-SDM (derived)
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/#url=Enterprise-Human-Resources-Integration-Statistical-Data-Mart
- **Observed Avg Null %**: 43.91%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 53.2

#### education_level
- **Business Name**: Education Level
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Highest level of education completed by the employee
- **Valid Values**: OPM education codes: 01-17 (No formal education through Doctorate)
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM Education Level codes
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: education_level_code (description)
- **Expected Missingness**: Yes - Self-reported; may be missing
- **Observed Avg Null %**: 0.07%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 79.9

#### education_level_bracket
- **Business Name**: Education Level Bracket
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Broad grouping of education levels for reporting
- **Valid Values**: Less than HS, HS/GED, Some College, Bachelor's, Master's, Doctorate
- **Source**: OPM Guide to Federal Workforce Data (derived from education_level)
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### education_level_code
- **Business Name**: Education Level Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: OPM standard code for education level
- **Valid Values**: 01-17 (OPM Education Level codes)
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Expected Missingness**: Yes - Self-reported; may be missing
- **Observed Avg Null %**: 1.20%
- **Missingness Category**: Low (1-5%)
- **Quality Score**: 78.8

#### flsa_category
- **Business Name**: FLSA Category
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Fair Labor Standards Act exemption status
- **Valid Values**: E (Exempt), N (Non-exempt)
- **Source**: FLSA; OPM FLSA guidance; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/flsa/
- **Code/Description Pair**: flsa_category_code (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### flsa_category_code
- **Business Name**: FLSA Category Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for FLSA category
- **Valid Values**: E, N
- **Source**: OPM FLSA codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/flsa/
- **Observed Avg Null %**: 0.10%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 82.8

#### grade
- **Business Name**: Grade/Level
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Grade or level of the position (GS grade, SL/EX level, wage grade, etc.)
- **Valid Values**: GS-01 through GS-15, SL, EX, ES, WG/WL/WK/WP grades, ST, SQ, etc.
- **Source**: OPM Classification standards; 5 CFR Part 511; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/
- **Expected Missingness**: Yes - May be NULL for pay plans without grades (ES, SL, ST, AD)
- **Observed Avg Null %**: 1.38%
- **Missingness Category**: Low (1-5%)
- **Quality Score**: 78.6

#### length_of_service_years
- **Business Name**: Length of Service (Years)
- **Data Type**: DOUBLE
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Total creditable federal civilian service in years
- **Valid Values**: 0.0 to 50+ years (decimal)
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM Service Computation Date
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.04%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### locality_pay_area
- **Business Name**: Locality Pay Area Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Geographic area for GS locality pay adjustment
- **Valid Values**: OPM locality pay area names (e.g., 'Washington-Baltimore-Arlington, DC-MD-VA-WV-PA')
- **Source**: OPM Locality Pay Tables; 5 CFR Part 531
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/salaries-wages/
- **Code/Description Pair**: locality_pay_area_code (description)
- **Expected Missingness**: Yes - Only for GS employees in locality pay areas; NULL for overseas/SES/EX
- **Observed Avg Null %**: 43.92%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 53.2

#### locality_pay_area_code
- **Business Name**: Locality Pay Area Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Code identifying the locality pay area
- **Valid Values**: OPM locality pay area codes (2-3 characters, e.g., 'DC', 'NY', 'LA')
- **Source**: OPM Locality Pay Tables; 5 CFR Part 531
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/salaries-wages/
- **Expected Missingness**: Yes - Only for GS employees in locality pay areas
- **Observed Avg Null %**: 43.92%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 53.2

#### nsftp_indicator
- **Business Name**: Non-Federal Senior Technical Professional Indicator
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Indicator for non-federal senior technical professional positions
- **Valid Values**: Y (Yes), N (No)
- **Source**: OPM EHRI-SDM (rarely used field)
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/#url=Enterprise-Human-Resources-Integration-Statistical-Data-Mart
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### occupational_category
- **Business Name**: Occupational Category
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Broad occupational category (Professional, Administrative, Technical, Clerical, Other)
- **Valid Values**: PATCO categories: Professional, Administrative, Technical, Clerical, Other
- **Source**: OPM PATCO classification; Guide to Federal Workforce Data
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Code/Description Pair**: occupational_category_code (description)
- **Observed Avg Null %**: 13.58%
- **Missingness Category**: High (10-25%)
- **Quality Score**: 66.4
- **Notes**: Separations: 13.6% null - higher missingness than Employment/Accessions

#### occupational_category_code
- **Business Name**: Occupational Category Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Code for PATCO occupational category
- **Valid Values**: P (Professional), A (Administrative), T (Technical), C (Clerical), O (Other)
- **Source**: OPM PATCO classification; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 39.42%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 40.6
- **Notes**: Separations: 39.4% null - significantly higher than Employment (0.06%) and Accessions (0.11%)

#### occupational_group
- **Business Name**: Occupational Group Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Occupational group title (collection of related series)
- **Valid Values**: OPM occupational group titles (e.g., 'Legal and Kindred', 'Information Technology')
- **Source**: OPM Handbook of Occupational Groups and Families
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/
- **Code/Description Pair**: occupational_group_code (description)
- **Observed Avg Null %**: 0.08%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 91.6

#### occupational_group_code
- **Business Name**: Occupational Group Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: 2-digit occupational group code
- **Valid Values**: 2-digit codes (e.g., 09=Legal, 15=IT, 02=HR, 18=Investigation)
- **Source**: OPM Handbook of Occupational Groups and Families
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/
- **Observed Avg Null %**: 0.08%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 91.6

#### occupational_series
- **Business Name**: Occupational Series Name
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: OPM occupational series title (e.g., 'General Attorney', 'Computer Scientist')
- **Valid Values**: Official OPM occupational series titles per Handbook of Occupational Groups
- **Source**: OPM Handbook of Occupational Groups and Families; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/
- **Code/Description Pair**: occupational_series_code (description)
- **Observed Avg Null %**: 0.08%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 91.6

#### occupational_series_code
- **Business Name**: Occupational Series Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: 4-digit OPM occupational series code
- **Valid Values**: 4-digit codes (e.g., 0905=General Attorney, 1550=Computer Science, 0201=HR Management)
- **Source**: OPM Handbook of Occupational Groups and Families; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/
- **Observed Avg Null %**: 1.30%
- **Missingness Category**: Low (1-5%)
- **Quality Score**: 78.7

#### pathways_group
- **Business Name**: Pathways Program Group
- **Data Type**: VARCHAR
- **Datasets**: Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Pathways Programs participant group (Internship, Recent Graduates, PMF)
- **Valid Values**: Internship Program, Recent Graduates Program, Presidential Management Fellows (PMF)
- **Source**: OPM Pathways Programs; 5 CFR Part 362; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/students-recent-graduates/
- **Expected Missingness**: Yes - Only applies to Pathways program participants; NULL otherwise
- **Observed Avg Null %**: 100.00%
- **Missingness Category**: Empty (90-100%)
- **Quality Score**: 40.0

#### pay_basis
- **Business Name**: Pay Basis
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Basis on which pay is computed (annual, hourly, daily, etc.)
- **Valid Values**: PA (Per Annum), PH (Per Hour), PD (Per Day), PW (Per Week), PM (Per Month), etc.
- **Source**: OPM Pay Basis codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Code/Description Pair**: pay_basis_code (description)
- **Observed Avg Null %**: 2.81%
- **Missingness Category**: Low (1-5%)
- **Quality Score**: 77.2
- **Notes**: Separations: 2.8% null - higher than Employment/Accessions

#### pay_basis_code
- **Business Name**: Pay Basis Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for pay basis
- **Valid Values**: PA, PH, PD, PW, PM, etc.
- **Source**: OPM Pay Basis codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Observed Avg Null %**: 4.02%
- **Missingness Category**: Low (1-5%)
- **Quality Score**: 76.0
- **Notes**: Separations: 4.0% null

#### pay_plan
- **Business Name**: Pay Plan
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Pay system covering the position
- **Valid Values**: GS (General Schedule), GL (GS Law Enforcement), ES (Senior Executive), SL (Senior Level), ST (Scientific/Professional), EX (Executive), WG/WL/WK/WP (Wage Grade), AD (Administratively Determined), VN (Veterans Health), VP (VHA Physician), etc.
- **Source**: OPM Pay Plans; 5 CFR Part 531; EHRI-SDM Pay Plan codes
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/pay-systems/
- **Code/Description Pair**: pay_plan_code (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### pay_plan_code
- **Business Name**: Pay Plan Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for pay plan
- **Valid Values**: 2-4 character codes (GS, GL, ES, SL, ST, EX, WG, WL, WK, WP, AD, VN, VP, etc.)
- **Source**: OPM Pay Plan codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/pay-systems/
- **Observed Avg Null %**: 1.22%
- **Missingness Category**: Low (1-5%)
- **Quality Score**: 78.8

#### personnel_action_effective_date_yyyymm
- **Business Name**: Personnel Action Effective Date (YYYYMM)
- **Data Type**: VARCHAR
- **Datasets**: Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Effective date of the personnel action in YYYYMM format
- **Valid Values**: YYYYMM format (e.g., 202201, 202202)
- **Source**: OPM EHRI-SDM Personnel Action Effective Date
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/#url=Enterprise-Human-Resources-Integration-Statistical-Data-Mart
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### personnel_office_identifier_code
- **Business Name**: Personnel Office Identifier (POI) Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Code identifying the servicing personnel office
- **Valid Values**: 8-character POI codes per OPM
- **Source**: OPM Personnel Office Identifier list; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Expected Missingness**: Yes - May be missing for some agencies
- **Observed Avg Null %**: 44.41%
- **Missingness Category**: Very High (25-50%)
- **Quality Score**: 52.7

#### position_occupied
- **Business Name**: Position Occupied
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Whether position is competitive service, excepted service, SES, SL/ST
- **Valid Values**: 1 (Competitive Service), 2 (Excepted Service), 3 (SES), 4 (SL/ST), etc.
- **Source**: 5 CFR Part 213; OPM Position Occupied codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/
- **Code/Description Pair**: position_occupied_code (description)
- **Observed Avg Null %**: 0.03%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 84.2

#### position_occupied_code
- **Business Name**: Position Occupied Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for position occupied
- **Valid Values**: 1, 2, 3, 4, etc.
- **Source**: OPM Position Occupied codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/
- **Observed Avg Null %**: 0.03%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 82.7

#### separation_category
- **Business Name**: Separation Category
- **Data Type**: VARCHAR
- **Datasets**: Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Type of separation (resignation, retirement, removal, transfer out, etc.)
- **Valid Values**: Resignation, Retirement, Removal, Transfer Out, Death, RIF, Termination, etc.
- **Source**: OPM Separations definitions; EHRI-SDM Separation Category codes
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Code/Description Pair**: separation_category_code (description)
- **Expected Missingness**: Yes - Separations dataset only
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0
- **Notes**: Separations only: Type of separation (resignation, retirement, removal, transfer, death, RIF)

#### separation_category_code
- **Business Name**: Separation Category Code
- **Data Type**: VARCHAR
- **Datasets**: Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for separation category
- **Valid Values**: OPM separation category codes (e.g., 1=Resignation, 2=Retirement, 3=Removal, 4=Transfer Out, etc.)
- **Source**: OPM Separation Category codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Expected Missingness**: Yes - Separations dataset only
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0
- **Notes**: Separations only: Code for separation_category

#### service_computation_date_leave
- **Business Name**: Service Computation Date (Leave)
- **Data Type**: TIMESTAMP
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Date used to calculate leave accrual rate (based on total creditable service)
- **Valid Values**: Date (YYYY-MM-DD); typically before hire date for prior service credit
- **Source**: 5 CFR Part 630; OPM Leave Administration
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/leave-administration/
- **Observed Avg Null %**: 0.01%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### source_file
- **Business Name**: Source File
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: INFERRED_UNCERTAIN
- **Official Definition**: No official OPM definition found; inferred from column name: source_file
- **Valid Values**: Unknown (inferred)
- **Source**: INFERRED - NO OFFICIAL SOURCE FOUND
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### stem_occupation
- **Business Name**: STEM Occupation Indicator
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Whether the position is classified as a STEM occupation
- **Valid Values**: Y (Yes), N (No)
- **Source**: OPM STEM occupation list; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Code/Description Pair**: stem_occupation_type (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### stem_occupation_type
- **Business Name**: STEM Occupation Type
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Type of STEM occupation (Science, Technology, Engineering, Mathematics)
- **Valid Values**: Science, Technology, Engineering, Mathematics, Non-STEM
- **Source**: OPM STEM occupation classification
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### step_or_rate_type
- **Business Name**: Step or Rate Type
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Step within grade or rate type for wage employees
- **Valid Values**: Step 01-10 (GS), Rate types for wage (e.g., '2'=Step 2, 'A'=Special rate)
- **Source**: OPM Pay Administration; 5 CFR Part 531
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/pay-administration/
- **Code/Description Pair**: step_or_rate_type_code (description)
- **Expected Missingness**: Yes - Only for graded positions; NULL for ungraded
- **Observed Avg Null %**: 0.21%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 86.9

#### step_or_rate_type_code
- **Business Name**: Step or Rate Type Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Code for step or rate type
- **Valid Values**: 01-10 for GS steps; alphanumeric for wage rates
- **Source**: OPM Pay Administration; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/pay-administration/
- **Expected Missingness**: Yes - Only for graded positions
- **Observed Avg Null %**: 1.42%
- **Missingness Category**: Low (1-5%)
- **Quality Score**: 78.6

#### supervisory_status
- **Business Name**: Supervisory Status
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Supervisory/managerial status of the position
- **Valid Values**: 0 (Non-supervisory), 1 (Supervisor), 2 (Manager), 3 (Executive), 4 (Senior Leader), 5 (Other)
- **Source**: OPM Supervisory Status codes; 5 CFR Part 551; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/supervisory-positions/
- **Code/Description Pair**: supervisory_status_code (description)
- **Expected Missingness**: Yes - May have low missingness but NULL for non-supervisory
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### supervisory_status_code
- **Business Name**: Supervisory Status Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for supervisory status
- **Valid Values**: 0, 1, 2, 3, 4, 5
- **Source**: OPM Supervisory Status codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/supervisory-positions/
- **Expected Missingness**: Yes - May have low missingness but NULL for non-supervisory
- **Observed Avg Null %**: 0.01%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### tenure
- **Business Name**: Tenure
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Tenure group of the employee
- **Valid Values**: Permanent (1), Temporary (2), Indefinite (3), etc. per OPM tenure groups
- **Source**: 5 CFR Part 315; OPM Tenure Groups; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/tenure/
- **Code/Description Pair**: tenure_code (description)
- **Observed Avg Null %**: 0.01%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### tenure_code
- **Business Name**: Tenure Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for tenure group
- **Valid Values**: 1 (Permanent), 2 (Temporary), 3 (Indefinite), etc.
- **Source**: OPM Tenure codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/hiring-information/tenure/
- **Observed Avg Null %**: 0.01%
- **Missingness Category**: Minimal (0-1%)
- **Quality Score**: 80.0

#### veteran_indicator
- **Business Name**: Veteran Indicator
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Indicates whether the employee is a veteran
- **Valid Values**: Y (Yes), N (No), or OPM veteran status codes
- **Source**: OPM Guide to Federal Workforce Data; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### work_schedule
- **Business Name**: Work Schedule
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Type of work schedule (full-time, part-time, intermittent, seasonal)
- **Valid Values**: F (Full-time), P (Part-time), I (Intermittent), S (Seasonal), etc.
- **Source**: 5 CFR Part 610; OPM Work Schedules; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/work-schedules/
- **Code/Description Pair**: work_schedule_code (description)
- **Observed Avg Null %**: 0.00%
- **Missingness Category**: Complete (0%)
- **Quality Score**: 100.0

#### work_schedule_code
- **Business Name**: Work Schedule Code
- **Data Type**: VARCHAR
- **Datasets**: Employment, Accessions, Separations
- **Definition Source**: OPM_OFFICIAL
- **Official Definition**: Standard code for work schedule
- **Valid Values**: F, P, I, S, etc.
- **Source**: OPM Work Schedule codes; EHRI-SDM
- **Reference**: https://www.opm.gov/policy-data-oversight/pay-leave/work-schedules/
- **Observed Avg Null %**: 1.20%
- **Missingness Category**: Low (1-5%)
- **Quality Score**: 78.8

## Code/Description Column Pairs

The following column pairs represent code/description relationships:
- **agency** ↔ **agency_code**
- **agency_subelement** ↔ **agency_subelement_code**
- **department** ↔ **department_code**
- **duty_station_state** ↔ **duty_station_state_country_territory_code**
- **duty_station_city** ↔ **duty_station_code**
- **duty_station_county** ↔ **duty_station_county_code**
- **duty_station_country** ↔ **duty_station_country_code**
- **core_based_statistical_area** ↔ **core_based_statistical_area_code**
- **consolidated_statistical_area** ↔ **consolidated_statistical_area_code**
- **locality_pay_area** ↔ **locality_pay_area_code**
- **occupational_series** ↔ **occupational_series_code**
- **occupational_group** ↔ **occupational_group_code**
- **occupational_category** ↔ **occupational_category_code**
- **pay_plan** ↔ **pay_plan_code**
- **step_or_rate_type** ↔ **step_or_rate_type_code**
- **pay_basis** ↔ **pay_basis_code**
- **appointment_type** ↔ **appointment_type_code**
- **tenure** ↔ **tenure_code**
- **work_schedule** ↔ **work_schedule_code**
- **position_occupied** ↔ **position_occupied_code**
- **supervisory_status** ↔ **supervisory_status_code**
- **flsa_category** ↔ **flsa_category_code**
- **bargaining_unit** ↔ **bargaining_unit_code**
- **education_level** ↔ **education_level_code**
- **accession_category** ↔ **accession_category_code**
- **separation_category** ↔ **separation_category_code**
- **stem_occupation** ↔ **stem_occupation_type**

## Columns with Expected Missingness
- **appointment_not_to_exceed_date**: Only applies to temporary/term appointments; NULL for permanent
- **pathways_group**: Only applies to Pathways program participants; NULL otherwise
- **accession_category**: Accessions dataset only; not in Employment/Separations
- **accession_category_code**: Accessions dataset only
- **separation_category**: Separations dataset only
- **separation_category_code**: Separations dataset only
- **drp_indicator**: Separations dataset only; only for DSR cases
- **annualized_adjusted_basic_pay**: High missingness expected for non-GS pay plans (wage, SES, etc.)
- **bargaining_unit**: Only for bargaining unit positions; NULL for non-covered
- **bargaining_unit_code**: Only for bargaining unit positions
- **bargaining_unit_status**: Only for bargaining unit positions
- **consolidated_statistical_area**: Only for locations within a CSA; NULL for non-CSA areas
- **consolidated_statistical_area_code**: Only for locations within a CSA
- **core_based_statistical_area**: Only for locations within a CBSA; NULL for non-CBSA areas
- **core_based_statistical_area_code**: Only for locations within a CBSA
- **duty_station_county**: Only for US locations; NULL for overseas
- **duty_station_county_code**: Only for US locations
- **duty_station_city**: May be NULL for overseas or non-standard locations
- **duty_station_code**: May be NULL for overseas or non-standard locations
- **locality_pay_area**: Only for GS employees in locality pay areas; NULL for overseas/SES/EX
- **locality_pay_area_code**: Only for GS employees in locality pay areas
- **supervisory_status**: May have low missingness but NULL for non-supervisory
- **supervisory_status_code**: May have low missingness but NULL for non-supervisory
- **personnel_office_identifier_code**: May be missing for some agencies
- **grade**: May be NULL for pay plans without grades (ES, SL, ST, AD)
- **step_or_rate_type**: Only for graded positions; NULL for ungraded
- **step_or_rate_type_code**: Only for graded positions
- **education_level**: Self-reported; may be missing
- **education_level_code**: Self-reported; may be missing

## Undocumented / Ambiguous Fields
- **source_file** (Employment): INFERRED_UNCERTAIN - No official OPM definition found; inferred from column name: source_file...
- **source_file** (Accessions): INFERRED_UNCERTAIN - No official OPM definition found; inferred from column name: source_file...
- **source_file** (Separations): INFERRED_UNCERTAIN - No official OPM definition found; inferred from column name: source_file...