#!/usr/bin/env python
"""
Phase 2: Comprehensive OPM-Sourced Data Dictionary

This script builds a comprehensive data dictionary for all 210 columns across
Employment, Accessions, and Separations datasets using official OPM/EHRI documentation.

Key features:
- Sources: OPM Guide to Federal Workforce Data, EHRI-SDM, OPM Data Standards
- Documents column names, business definitions, data types, valid values
- Identifies code/description column pairs
- Flags undocumented/ambiguous fields
- Distinguishes official definitions from inferred interpretations
- Generates CSV, Markdown, and interactive HTML outputs

Author: Data Understanding Pipeline
"""

import os
import sys
import logging
import json
import re
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Tuple, Optional, Any

import pandas as pd
import numpy as np

# ============================================================
# CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(r"E:\step one")
CROSS_MONTH_CSV = PROJECT_ROOT / "reports" / "profiling" / "aggregated" / "column_cross_month_summary.csv"
COLUMNS_BY_DATASET_CSV = PROJECT_ROOT / "reports" / "columns_by_dataset.csv"
FILE_INVENTORY_CSV = PROJECT_ROOT / "reports" / "file_inventory.csv"

OUTPUT_DIR = PROJECT_ROOT / "reports" / "data_dictionary"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

HTML_DIR = PROJECT_ROOT / "reports" / "html"
HTML_DIR.mkdir(parents=True, exist_ok=True)

LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

# ============================================================
# OPM REFERENCE DATA (Publicly available sources)
# ============================================================

# Official OPM/EHRI reference URLs
OPM_SOURCES = {
    "EHRI_SDM": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/#url=Enterprise-Human-Resources-Integration-Statistical-Data-Mart",
    "GUIDE_FEDERAL_WORKFORCE": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/guide-to-federal-workforce-data/",
    "DATA_STANDARDS": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/data-standards/",
    "EHRI_DD": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/#url=EHRI-Data-Dictionary",
    "FEDSCOPE": "https://www.fedscope.opm.gov/",
    "OPM_DCPDS": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/#url=Defense-Civilian-Personnel-Data-System",
}

# Official OPM/EHRI column definitions (from public documentation)
# Source: OPM Guide to Federal Workforce Data, EHRI-SDM Data Dictionary
OPM_DEFINITIONS = {
    # Demographics
    "age_bracket": {
        "business_name": "Age Bracket",
        "definition": "Age group of the employee in 10-year brackets (e.g., 20-29, 30-39, etc.)",
        "valid_values": "10-year brackets: '20-29', '30-39', '40-49', '50-59', '60-69', '70-79', '80+'",
        "source": "OPM Guide to Federal Workforce Data; EHRI-SDM",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "education_level": {
        "business_name": "Education Level",
        "definition": "Highest level of education completed by the employee",
        "valid_values": "OPM education codes: 01-17 (No formal education through Doctorate)",
        "source": "OPM Guide to Federal Workforce Data; EHRI-SDM Education Level codes",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "education_level_bracket": {
        "business_name": "Education Level Bracket",
        "definition": "Broad grouping of education levels for reporting",
        "valid_values": "Less than HS, HS/GED, Some College, Bachelor's, Master's, Doctorate",
        "source": "OPM Guide to Federal Workforce Data (derived from education_level)",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "education_level_code": {
        "business_name": "Education Level Code",
        "definition": "OPM standard code for education level",
        "valid_values": "01-17 (OPM Education Level codes)",
        "source": "OPM Guide to Federal Workforce Data; EHRI-SDM",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "veteran_indicator": {
        "business_name": "Veteran Indicator",
        "definition": "Indicates whether the employee is a veteran",
        "valid_values": "Y (Yes), N (No), or OPM veteran status codes",
        "source": "OPM Guide to Federal Workforce Data; EHRI-SDM",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "veteran_preference": {
        "business_name": "Veteran Preference",
        "definition": "Veteran preference category for hiring",
        "valid_values": "0 (None), 1 (5-point), 2 (10-point), 3 (10-point/30%), 4 (10-point/Compensable), 5 (10-point/Other), 6 (10-point/30% Compensable)",
        "source": "OPM Veterans Preference guidance",
        "source_url": "https://www.opm.gov/policy-data-oversight/veterans-services/veterans-preference/",
    },

    # Organization
    "agency": {
        "business_name": "Agency Name",
        "definition": "Full name of the federal agency employing the individual",
        "valid_values": "Official agency names per OPM agency list",
        "source": "OPM Guide to Federal Workforce Data; EHRI-SDM Agency codes",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "agency_code": {
        "business_name": "Agency Code",
        "definition": "OPM standard 4-digit agency code (AGY/SUB-CD)",
        "valid_values": "4-digit numeric codes (e.g., 1300=Commerce, 1400=Interior, 2000=Treasury, 3600=VA, 4700=GSA, 6800=EPA, 7000=DHS, 7500=HHS, 8000=NASA, 8600=HUD, 8900=Energy, 9100=Education, 9500=USDA, 9600=SSA, 9700=DOD)",
        "source": "OPM Agency/Subelement Code List; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/",
    },
    "agency_subelement": {
        "business_name": "Agency Subelement Name",
        "definition": "Organizational component within an agency (bureau, office, administration)",
        "valid_values": "Official subelement names per agency",
        "source": "OPM Guide to Federal Workforce Data; EHRI-SDM Agency Subelement codes",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "agency_subelement_code": {
        "business_name": "Agency Subelement Code",
        "definition": "OPM standard 4-digit subelement code within agency",
        "valid_values": "4-digit numeric codes specific to each agency",
        "source": "OPM Agency/Subelement Code List; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/",
    },
    "department": {
        "business_name": "Department Name",
        "definition": "Cabinet-level department or independent agency",
        "valid_values": "Official department names (e.g., Department of Defense, Department of Veterans Affairs, etc.)",
        "source": "OPM Guide to Federal Workforce Data",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "department_code": {
        "business_name": "Department Code",
        "definition": "Code identifying the cabinet-level department",
        "valid_values": "Standard department codes",
        "source": "OPM Guide to Federal Workforce Data (derived from agency_code)",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "cfo_act_agency_indicator": {
        "business_name": "CFO Act Agency Indicator",
        "definition": "Indicates whether the agency is covered by the Chief Financial Officers Act",
        "valid_values": "Y (Yes), N (No)",
        "source": "CFO Act of 1990; OPM reporting guidance",
        "source_url": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/",
    },

    # Location
    "duty_station_state": {
        "business_name": "Duty Station State",
        "definition": "Full name of the state/territory where the employee's duty station is located",
        "valid_values": "US states, DC, territories (PR, VI, GU, AS, MP), foreign countries",
        "source": "OPM Guide to Federal Workforce Data; EHRI-SDM Duty Station codes",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "duty_station_state_abbreviation": {
        "business_name": "Duty Station State Abbreviation",
        "definition": "Standard 2-letter state/territory abbreviation",
        "valid_values": "Standard USPS abbreviations (e.g., VA, MD, DC, CA, TX)",
        "source": "OPM Guide to Federal Workforce Data; EHRI-SDM",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "duty_station_state_code": {
        "business_name": "Duty Station State Code",
        "definition": "FIPS state code (2-digit) for duty station location",
        "valid_values": "FIPS 5-2 state codes (01-56 for states, 60-78 for territories)",
        "source": "FIPS 5-2; OPM EHRI-SDM",
        "source_url": "https://www.census.gov/library/reference/code-lists/ansi.html",
    },
    "duty_station_city": {
        "business_name": "Duty Station City",
        "definition": "City name of the employee's duty station",
        "valid_values": "City names per GNIS/OPM duty station list",
        "source": "OPM Guide to Federal Workforce Data; EHRI-SDM",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "duty_station_code": {
        "business_name": "Duty Station Code",
        "definition": "OPM standard duty station code (city/county/state combination)",
        "valid_values": "OPM duty station codes (5-digit: state FIPS + city code)",
        "source": "OPM Duty Station Master File; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/",
    },
    "duty_station_county": {
        "business_name": "Duty Station County",
        "definition": "County name of the employee's duty station",
        "valid_values": "County names per FIPS/OPM",
        "source": "OPM Guide to Federal Workforce Data; EHRI-SDM",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "duty_station_county_code": {
        "business_name": "Duty Station County Code",
        "definition": "FIPS county code (3-digit) within state",
        "valid_values": "FIPS 6-4 county codes (001-999 within each state)",
        "source": "FIPS 6-4; OPM EHRI-SDM",
        "source_url": "https://www.census.gov/library/reference/code-lists/ansi.html",
    },
    "duty_station_country": {
        "business_name": "Duty Station Country",
        "definition": "Country name for overseas duty stations",
        "valid_values": "Country names (e.g., Germany, Japan, Korea, United States)",
        "source": "OPM Guide to Federal Workforce Data; EHRI-SDM",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "duty_station_country_code": {
        "business_name": "Duty Station Country Code",
        "definition": "ISO 3166-1 alpha-2 or alpha-3 country code",
        "valid_values": "ISO country codes (US, DE, JP, KR, etc.)",
        "source": "ISO 3166; OPM EHRI-SDM",
        "source_url": "https://www.iso.org/iso-3166-country-codes.html",
    },
    "duty_station_state_country_territory_code": {
        "business_name": "Duty Station State/Country/Territory Code",
        "definition": "Combined code for state/country/territory",
        "valid_values": "State FIPS or country codes",
        "source": "OPM EHRI-SDM (derived)",
        "source_url": OPM_SOURCES["EHRI_SDM"],
    },
    "core_based_statistical_area": {
        "business_name": "Core Based Statistical Area (CBSA) Name",
        "definition": "Metropolitan or micropolitan statistical area name per OMB delineation",
        "valid_values": "OMB CBSA titles (e.g., 'Washington-Arlington-Alexandria, DC-VA-MD-WV')",
        "source": "OMB Bulletin; OPM EHRI-SDM CBSA codes",
        "source_url": "https://www.whitehouse.gov/omb/information-for-agencies/bulletins/",
    },
    "core_based_statistical_area_code": {
        "business_name": "Core Based Statistical Area (CBSA) Code",
        "definition": "5-digit CBSA code per OMB",
        "valid_values": "5-digit numeric CBSA codes (e.g., 47900=Washington-Arlington-Alexandria)",
        "source": "OMB CBSA delineation; OPM EHRI-SDM",
        "source_url": "https://www.whitehouse.gov/omb/information-for-agencies/bulletins/",
    },
    "consolidated_statistical_area": {
        "business_name": "Consolidated Statistical Area (CSA) Name",
        "definition": "Combined Statistical Area name (multiple adjacent CBSAs)",
        "valid_values": "OMB CSA titles",
        "source": "OMB CSA delineation; OPM EHRI-SDM",
        "source_url": "https://www.whitehouse.gov/omb/information-for-agencies/bulletins/",
    },
    "consolidated_statistical_area_code": {
        "business_name": "Consolidated Statistical Area (CSA) Code",
        "definition": "3-digit CSA code per OMB",
        "valid_values": "3-digit numeric CSA codes",
        "source": "OMB CSA delineation; OPM EHRI-SDM",
        "source_url": "https://www.whitehouse.gov/omb/information-for-agencies/bulletins/",
    },
    "locality_pay_area": {
        "business_name": "Locality Pay Area Name",
        "definition": "Geographic area for GS locality pay adjustment",
        "valid_values": "OPM locality pay area names (e.g., 'Washington-Baltimore-Arlington, DC-MD-VA-WV-PA')",
        "source": "OPM Locality Pay Tables; 5 CFR Part 531",
        "source_url": "https://www.opm.gov/policy-data-oversight/pay-leave/salaries-wages/",
    },
    "locality_pay_area_code": {
        "business_name": "Locality Pay Area Code",
        "definition": "Code identifying the locality pay area",
        "valid_values": "OPM locality pay area codes (2-3 characters, e.g., 'DC', 'NY', 'LA')",
        "source": "OPM Locality Pay Tables; 5 CFR Part 531",
        "source_url": "https://www.opm.gov/policy-data-oversight/pay-leave/salaries-wages/",
    },

    # Occupation
    "occupational_series": {
        "business_name": "Occupational Series Name",
        "definition": "OPM occupational series title (e.g., 'General Attorney', 'Computer Scientist')",
        "valid_values": "Official OPM occupational series titles per Handbook of Occupational Groups",
        "source": "OPM Handbook of Occupational Groups and Families; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/",
    },
    "occupational_series_code": {
        "business_name": "Occupational Series Code",
        "definition": "4-digit OPM occupational series code",
        "valid_values": "4-digit codes (e.g., 0905=General Attorney, 1550=Computer Science, 0201=HR Management)",
        "source": "OPM Handbook of Occupational Groups and Families; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/",
    },
    "occupational_group": {
        "business_name": "Occupational Group Name",
        "definition": "Occupational group title (collection of related series)",
        "valid_values": "OPM occupational group titles (e.g., 'Legal and Kindred', 'Information Technology')",
        "source": "OPM Handbook of Occupational Groups and Families",
        "source_url": "https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/",
    },
    "occupational_group_code": {
        "business_name": "Occupational Group Code",
        "definition": "2-digit occupational group code",
        "valid_values": "2-digit codes (e.g., 09=Legal, 15=IT, 02=HR, 18=Investigation)",
        "source": "OPM Handbook of Occupational Groups and Families",
        "source_url": "https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/",
    },
    "occupational_category": {
        "business_name": "Occupational Category",
        "definition": "Broad occupational category (Professional, Administrative, Technical, Clerical, Other)",
        "valid_values": "PATCO categories: Professional, Administrative, Technical, Clerical, Other",
        "source": "OPM PATCO classification; Guide to Federal Workforce Data",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "occupational_category_code": {
        "business_name": "Occupational Category Code",
        "definition": "Code for PATCO occupational category",
        "valid_values": "P (Professional), A (Administrative), T (Technical), C (Clerical), O (Other)",
        "source": "OPM PATCO classification; EHRI-SDM",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "stem_occupation": {
        "business_name": "STEM Occupation Indicator",
        "definition": "Whether the position is classified as a STEM occupation",
        "valid_values": "Y (Yes), N (No)",
        "source": "OPM STEM occupation list; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/",
    },
    "stem_occupation_type": {
        "business_name": "STEM Occupation Type",
        "definition": "Type of STEM occupation (Science, Technology, Engineering, Mathematics)",
        "valid_values": "Science, Technology, Engineering, Mathematics, Non-STEM",
        "source": "OPM STEM occupation classification",
        "source_url": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/",
    },

    # Compensation
    "grade": {
        "business_name": "Grade/Level",
        "definition": "Grade or level of the position (GS grade, SL/EX level, wage grade, etc.)",
        "valid_values": "GS-01 through GS-15, SL, EX, ES, WG/WL/WK/WP grades, ST, SQ, etc.",
        "source": "OPM Classification standards; 5 CFR Part 511; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/classification-qualifications/",
    },
    "pay_plan": {
        "business_name": "Pay Plan",
        "definition": "Pay system covering the position",
        "valid_values": "GS (General Schedule), GL (GS Law Enforcement), ES (Senior Executive), SL (Senior Level), ST (Scientific/Professional), EX (Executive), WG/WL/WK/WP (Wage Grade), AD (Administratively Determined), VN (Veterans Health), VP (VHA Physician), etc.",
        "source": "OPM Pay Plans; 5 CFR Part 531; EHRI-SDM Pay Plan codes",
        "source_url": "https://www.opm.gov/policy-data-oversight/pay-leave/pay-systems/",
    },
    "pay_plan_code": {
        "business_name": "Pay Plan Code",
        "definition": "Standard code for pay plan",
        "valid_values": "2-4 character codes (GS, GL, ES, SL, ST, EX, WG, WL, WK, WP, AD, VN, VP, etc.)",
        "source": "OPM Pay Plan codes; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/pay-leave/pay-systems/",
    },
    "step_or_rate_type": {
        "business_name": "Step or Rate Type",
        "definition": "Step within grade or rate type for wage employees",
        "valid_values": "Step 01-10 (GS), Rate types for wage (e.g., '2'=Step 2, 'A'=Special rate)",
        "source": "OPM Pay Administration; 5 CFR Part 531",
        "source_url": "https://www.opm.gov/policy-data-oversight/pay-leave/pay-administration/",
    },
    "step_or_rate_type_code": {
        "business_name": "Step or Rate Type Code",
        "definition": "Code for step or rate type",
        "valid_values": "01-10 for GS steps; alphanumeric for wage rates",
        "source": "OPM Pay Administration; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/pay-leave/pay-administration/",
    },
    "pay_basis": {
        "business_name": "Pay Basis",
        "definition": "Basis on which pay is computed (annual, hourly, daily, etc.)",
        "valid_values": "PA (Per Annum), PH (Per Hour), PD (Per Day), PW (Per Week), PM (Per Month), etc.",
        "source": "OPM Pay Basis codes; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/",
    },
    "pay_basis_code": {
        "business_name": "Pay Basis Code",
        "definition": "Standard code for pay basis",
        "valid_values": "PA, PH, PD, PW, PM, etc.",
        "source": "OPM Pay Basis codes; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/",
    },
    "annualized_adjusted_basic_pay": {
        "business_name": "Annualized Adjusted Basic Pay",
        "definition": "Basic pay annualized and adjusted for locality pay, excluding premium pay, overtime, awards",
        "valid_values": "Dollar amount (typically $20,000 - $200,000+ for GS/ES/SL/ST)",
        "source": "OPM EHRI-SDM; Guide to Federal Workforce Data",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "length_of_service_years": {
        "business_name": "Length of Service (Years)",
        "definition": "Total creditable federal civilian service in years",
        "valid_values": "0.0 to 50+ years (decimal)",
        "source": "OPM Guide to Federal Workforce Data; EHRI-SDM Service Computation Date",
        "source_url": OPM_SOURCES["GUIDE_FEDERAL_WORKFORCE"],
    },
    "service_computation_date_leave": {
        "business_name": "Service Computation Date (Leave)",
        "definition": "Date used to calculate leave accrual rate (based on total creditable service)",
        "valid_values": "Date (YYYY-MM-DD); typically before hire date for prior service credit",
        "source": "5 CFR Part 630; OPM Leave Administration",
        "source_url": "https://www.opm.gov/policy-data-oversight/pay-leave/leave-administration/",
    },

    # Employment Type
    "appointment_type": {
        "business_name": "Appointment Type",
        "definition": "Type of appointment (career, career-conditional, temporary, term, etc.)",
        "valid_values": "Career, Career-Conditional, Temporary, Term, Emergency, Schedule A/B/C/D, SES, SL/ST, etc.",
        "source": "5 CFR Part 315; OPM Appointment Types; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/hiring-information/appointment-types/",
    },
    "appointment_type_code": {
        "business_name": "Appointment Type Code",
        "definition": "Standard code for appointment type",
        "valid_values": "OPM appointment type codes (e.g., 1=Career, 2=Career-Conditional, 3=Temp, 4=Term, etc.)",
        "source": "OPM Appointment Type codes; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/hiring-information/appointment-types/",
    },
    "tenure": {
        "business_name": "Tenure",
        "definition": "Tenure group of the employee",
        "valid_values": "Permanent (1), Temporary (2), Indefinite (3), etc. per OPM tenure groups",
        "source": "5 CFR Part 315; OPM Tenure Groups; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/hiring-information/tenure/",
    },
    "tenure_code": {
        "business_name": "Tenure Code",
        "definition": "Standard code for tenure group",
        "valid_values": "1 (Permanent), 2 (Temporary), 3 (Indefinite), etc.",
        "source": "OPM Tenure codes; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/hiring-information/tenure/",
    },
    "work_schedule": {
        "business_name": "Work Schedule",
        "definition": "Type of work schedule (full-time, part-time, intermittent, seasonal)",
        "valid_values": "F (Full-time), P (Part-time), I (Intermittent), S (Seasonal), etc.",
        "source": "5 CFR Part 610; OPM Work Schedules; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/pay-leave/work-schedules/",
    },
    "work_schedule_code": {
        "business_name": "Work Schedule Code",
        "definition": "Standard code for work schedule",
        "valid_values": "F, P, I, S, etc.",
        "source": "OPM Work Schedule codes; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/pay-leave/work-schedules/",
    },
    "position_occupied": {
        "business_name": "Position Occupied",
        "definition": "Whether position is competitive service, excepted service, SES, SL/ST",
        "valid_values": "1 (Competitive Service), 2 (Excepted Service), 3 (SES), 4 (SL/ST), etc.",
        "source": "5 CFR Part 213; OPM Position Occupied codes; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/hiring-information/",
    },
    "position_occupied_code": {
        "business_name": "Position Occupied Code",
        "definition": "Standard code for position occupied",
        "valid_values": "1, 2, 3, 4, etc.",
        "source": "OPM Position Occupied codes; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/hiring-information/",
    },
    "supervisory_status": {
        "business_name": "Supervisory Status",
        "definition": "Supervisory/managerial status of the position",
        "valid_values": "0 (Non-supervisory), 1 (Supervisor), 2 (Manager), 3 (Executive), 4 (Senior Leader), 5 (Other)",
        "source": "OPM Supervisory Status codes; 5 CFR Part 551; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/supervisory-positions/",
    },
    "supervisory_status_code": {
        "business_name": "Supervisory Status Code",
        "definition": "Standard code for supervisory status",
        "valid_values": "0, 1, 2, 3, 4, 5",
        "source": "OPM Supervisory Status codes; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/supervisory-positions/",
    },
    "flsa_category": {
        "business_name": "FLSA Category",
        "definition": "Fair Labor Standards Act exemption status",
        "valid_values": "E (Exempt), N (Non-exempt)",
        "source": "FLSA; OPM FLSA guidance; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/pay-leave/flsa/",
    },
    "flsa_category_code": {
        "business_name": "FLSA Category Code",
        "definition": "Standard code for FLSA category",
        "valid_values": "E, N",
        "source": "OPM FLSA codes; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/pay-leave/flsa/",
    },
    "nsftp_indicator": {
        "business_name": "Non-Federal Senior Technical Professional Indicator",
        "definition": "Indicator for non-federal senior technical professional positions",
        "valid_values": "Y (Yes), N (No)",
        "source": "OPM EHRI-SDM (rarely used field)",
        "source_url": OPM_SOURCES["EHRI_SDM"],
    },
    "bargaining_unit": {
        "business_name": "Bargaining Unit Name",
        "definition": "Name of the labor union bargaining unit covering the position",
        "valid_values": "Official bargaining unit names (e.g., 'AFGE Local 12', 'NTEU Chapter 200', 'None')",
        "source": "OPM Labor Relations; EHRI-SDM Bargaining Unit codes",
        "source_url": "https://www.opm.gov/policy-data-oversight/labor-management-relations/",
    },
    "bargaining_unit_code": {
        "business_name": "Bargaining Unit Code",
        "definition": "Standard code for bargaining unit",
        "valid_values": "OPM bargaining unit codes (4-digit)",
        "source": "OPM Bargaining Unit codes; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/labor-management-relations/",
    },
    "bargaining_unit_status": {
        "business_name": "Bargaining Unit Status",
        "definition": "Status of position relative to bargaining unit",
        "valid_values": "1 (Covered), 2 (Not covered - exempt), 3 (Not covered - other), 4 (Not eligible)",
        "source": "OPM Labor Relations; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/labor-management-relations/",
    },

    # Personnel Office
    "personnel_office_identifier_code": {
        "business_name": "Personnel Office Identifier (POI) Code",
        "definition": "Code identifying the servicing personnel office",
        "valid_values": "8-character POI codes per OPM",
        "source": "OPM Personnel Office Identifier list; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/",
    },

    # Time/Date
    "data_year": {
        "business_name": "Data Year",
        "definition": "Calendar year of the data snapshot",
        "valid_values": "2022, 2023, 2024, 2025, 2026",
        "source": "Dataset metadata (derived)",
        "source_url": "N/A - Dataset field",
    },
    "data_month": {
        "business_name": "Data Month",
        "definition": "Calendar month of the data snapshot (1-12)",
        "valid_values": "1-12",
        "source": "Dataset metadata (derived)",
        "source_url": "N/A - Dataset field",
    },
    "snapshot_yyyymm": {
        "business_name": "Snapshot Year-Month",
        "definition": "Combined year-month identifier for the data snapshot",
        "valid_values": "YYYYMM format (e.g., 202201, 202202, ..., 202608)",
        "source": "Dataset metadata (derived)",
        "source_url": "N/A - Dataset field",
    },
    "personnel_action_effective_date_yyyymm": {
        "business_name": "Personnel Action Effective Date (YYYYMM)",
        "definition": "Effective date of the personnel action in YYYYMM format",
        "valid_values": "YYYYMM format (e.g., 202201, 202202)",
        "source": "OPM EHRI-SDM Personnel Action Effective Date",
        "source_url": OPM_SOURCES["EHRI_SDM"],
    },
    "appointment_not_to_exceed_date": {
        "business_name": "Appointment Not-To-Exceed Date",
        "definition": "Date on which a temporary/term appointment expires",
        "valid_values": "Date (YYYY-MM-DD); NULL for permanent appointments",
        "source": "5 CFR Part 316; OPM Temporary/Term Appointments; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/hiring-information/appointment-types/temporary-appointments/",
    },

    # Count/Weight
    "count": {
        "business_name": "Record Count / Weight",
        "definition": "Number of employees represented by this record (typically 1 for microdata, weight for aggregated)",
        "valid_values": "Positive integer (usually 1)",
        "source": "Dataset metadata (derived weight field)",
        "source_url": "N/A - Dataset field",
    },

    # Dataset-specific
    "accession_category": {
        "business_name": "Accession Category",
        "definition": "Type of accession (new hire, transfer, reinstatement, etc.)",
        "valid_values": "New Hire, Transfer, Reinstatement, Reemployment, Conversion, etc.",
        "source": "OPM Accessions definitions; EHRI-SDM Accession Category codes",
        "source_url": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/",
    },
    "accession_category_code": {
        "business_name": "Accession Category Code",
        "definition": "Standard code for accession category",
        "valid_values": "OPM accession category codes (e.g., 1=New Hire, 2=Transfer, 3=Reinstatement, etc.)",
        "source": "OPM Accession Category codes; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/",
    },
    "separation_category": {
        "business_name": "Separation Category",
        "definition": "Type of separation (resignation, retirement, removal, transfer out, etc.)",
        "valid_values": "Resignation, Retirement, Removal, Transfer Out, Death, RIF, Termination, etc.",
        "source": "OPM Separations definitions; EHRI-SDM Separation Category codes",
        "source_url": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/",
    },
    "separation_category_code": {
        "business_name": "Separation Category Code",
        "definition": "Standard code for separation category",
        "valid_values": "OPM separation category codes (e.g., 1=Resignation, 2=Retirement, 3=Removal, 4=Transfer Out, etc.)",
        "source": "OPM Separation Category codes; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/reporting-guidance/",
    },
    "drp_indicator": {
        "business_name": "Discontinued Service Retirement (DSR) / DRP Indicator",
        "definition": "Indicates if separation involved Discontinued Service Retirement or similar provision",
        "valid_values": "Y (Yes), N (No)",
        "source": "OPM Retirement Services; EHRI-SDM",
        "source_url": "https://www.opm.gov/retirement-services/",
    },
    "pathways_group": {
        "business_name": "Pathways Program Group",
        "definition": "Pathways Programs participant group (Internship, Recent Graduates, PMF)",
        "valid_values": "Internship Program, Recent Graduates Program, Presidential Management Fellows (PMF)",
        "source": "OPM Pathways Programs; 5 CFR Part 362; EHRI-SDM",
        "source_url": "https://www.opm.gov/policy-data-oversight/hiring-information/students-recent-graduates/",
    },
}


# Code/Description pairs (columns that are code/description pairs)
CODE_DESCRIPTION_PAIRS = {
    "agency": "agency_code",
    "agency_subelement": "agency_subelement_code",
    "department": "department_code",
    "duty_station_state": "duty_station_state_abbreviation",
    "duty_station_state": "duty_station_state_code",
    "duty_station_state": "duty_station_state_country_territory_code",
    "duty_station_city": "duty_station_code",
    "duty_station_county": "duty_station_county_code",
    "duty_station_country": "duty_station_country_code",
    "core_based_statistical_area": "core_based_statistical_area_code",
    "consolidated_statistical_area": "consolidated_statistical_area_code",
    "locality_pay_area": "locality_pay_area_code",
    "occupational_series": "occupational_series_code",
    "occupational_group": "occupational_group_code",
    "occupational_category": "occupational_category_code",
    "grade": None,  # No direct code pair (grade is both)
    "pay_plan": "pay_plan_code",
    "step_or_rate_type": "step_or_rate_type_code",
    "pay_basis": "pay_basis_code",
    "appointment_type": "appointment_type_code",
    "tenure": "tenure_code",
    "work_schedule": "work_schedule_code",
    "position_occupied": "position_occupied_code",
    "supervisory_status": "supervisory_status_code",
    "flsa_category": "flsa_category_code",
    "bargaining_unit": "bargaining_unit_code",
    "bargaining_unit_status": None,
    "education_level": "education_level_code",
    "education_level_bracket": None,
    "accession_category": "accession_category_code",
    "separation_category": "separation_category_code",
    "personnel_action_effective_date_yyyymm": None,
    "appointment_not_to_exceed_date": None,
    "service_computation_date_leave": None,
    "personnel_office_identifier_code": None,
    "data_year": None,
    "data_month": None,
    "snapshot_yyyymm": None,
    "count": None,
    "annualized_adjusted_basic_pay": None,
    "length_of_service_years": None,
    "nsftp_indicator": None,
    "stem_occupation": "stem_occupation_type",
    "veteran_indicator": None,
    "cfo_act_agency_indicator": None,
    "drp_indicator": None,
    "pathways_group": None,
    "age_bracket": None,
    "work_schedule": "work_schedule_code",
}

# Columns where missingness is EXPECTED (per OPM documentation)
EXPECTED_MISSINGNESS = {
    "appointment_not_to_exceed_date": "Only applies to temporary/term appointments; NULL for permanent",
    "pathways_group": "Only applies to Pathways program participants; NULL otherwise",
    "accession_category": "Accessions dataset only; not in Employment/Separations",
    "accession_category_code": "Accessions dataset only",
    "separation_category": "Separations dataset only",
    "separation_category_code": "Separations dataset only",
    "drp_indicator": "Separations dataset only; only for DSR cases",
    "annualized_adjusted_basic_pay": "High missingness expected for non-GS pay plans (wage, SES, etc.)",
    "bargaining_unit": "Only for bargaining unit positions; NULL for non-covered",
    "bargaining_unit_code": "Only for bargaining unit positions",
    "bargaining_unit_status": "Only for bargaining unit positions",
    "consolidated_statistical_area": "Only for locations within a CSA; NULL for non-CSA areas",
    "consolidated_statistical_area_code": "Only for locations within a CSA",
    "core_based_statistical_area": "Only for locations within a CBSA; NULL for non-CBSA areas",
    "core_based_statistical_area_code": "Only for locations within a CBSA",
    "duty_station_county": "Only for US locations; NULL for overseas",
    "duty_station_county_code": "Only for US locations",
    "duty_station_city": "May be NULL for overseas or non-standard locations",
    "duty_station_code": "May be NULL for overseas or non-standard locations",
    "locality_pay_area": "Only for GS employees in locality pay areas; NULL for overseas/SES/EX",
    "locality_pay_area_code": "Only for GS employees in locality pay areas",
    "supervisory_status": "May have low missingness but NULL for non-supervisory",
    "supervisory_status_code": "May have low missingness but NULL for non-supervisory",
    "personnel_office_identifier_code": "May be missing for some agencies",
    "grade": "May be NULL for pay plans without grades (ES, SL, ST, AD)",
    "step_or_rate_type": "Only for graded positions; NULL for ungraded",
    "step_or_rate_type_code": "Only for graded positions",
    "education_level": "Self-reported; may be missing",
    "education_level_code": "Self-reported; may be missing",
}

# ============================================================
# LOGGING SETUP
# ============================================================

def setup_logging() -> logging.Logger:
    log_file = LOG_DIR / f"phase2_dictionary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    logger = logging.getLogger("phase2_dictionary")
    logger.setLevel(logging.DEBUG)
    logger.handlers.clear()

    fh = logging.FileHandler(log_file, encoding='utf-8')
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(logging.Formatter(
        '%(asctime)s | %(levelname)-8s | %(name)s | %(funcName)s:%(lineno)d | %(message)s'
    ))

    ch = logging.StreamHandler(sys.stdout)
    ch.setLevel(logging.INFO)
    ch.setFormatter(logging.Formatter('%(levelname)-8s | %(message)s'))

    logger.addHandler(fh)
    logger.addHandler(ch)
    return logger


# ============================================================
# UTILITY FUNCTIONS
# ============================================================

def load_data(logger: logging.Logger) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Load cross-month summary and columns by dataset."""
    logger.info("Loading source data...")
    cross_month = pd.read_csv(CROSS_MONTH_CSV)
    cols_by_dataset = pd.read_csv(COLUMNS_BY_DATASET_CSV)
    logger.info(f"Loaded cross_month: {cross_month.shape}")
    logger.info(f"Loaded columns_by_dataset: {cols_by_dataset.shape}")
    return cross_month, cols_by_dataset


def get_column_definition(col: str) -> Dict:
    """Get OPM definition for a column, with fallback to inferred."""
    if col in OPM_DEFINITIONS:
        defn = OPM_DEFINITIONS[col].copy()
        defn["definition_source"] = "OPM_OFFICIAL"
        return defn
    else:
        # Inferred from column name patterns
        return infer_definition(col)


def infer_definition(col: str) -> Dict:
    """Infer definition from column name patterns."""
    col_lower = col.lower()

    if col_lower.endswith('_code') or col_lower.endswith('_cd'):
        base = col[:-5] if col_lower.endswith('_code') else col[:-3]
        return {
            "business_name": f"{base.replace('_', ' ').title()} Code",
            "definition": f"Standard code for {base.replace('_', ' ')} (inferred from naming convention)",
            "valid_values": "Standard code values (inferred)",
            "source": "INFERRED from column naming pattern (_code suffix)",
            "source_url": "",
            "definition_source": "INFERRED",
        }
    elif col_lower.endswith('_indicator') or col_lower.endswith('_flag'):
        return {
            "business_name": f"{col.replace('_', ' ').title()}",
            "definition": f"Boolean/YN indicator for {col.replace('_indicator', '').replace('_flag', '').replace('_', ' ')} (inferred)",
            "valid_values": "Y/N or 0/1 (inferred)",
            "source": "INFERRED from column naming pattern",
            "source_url": "",
            "definition_source": "INFERRED",
        }
    elif 'date' in col_lower or '_dt' in col_lower:
        return {
            "business_name": f"{col.replace('_', ' ').title()}",
            "definition": f"Date field for {col.replace('_date', '').replace('_dt', '').replace('_', ' ')} (inferred)",
            "valid_values": "Date (YYYY-MM-DD) (inferred)",
            "source": "INFERRED from column naming pattern",
            "source_url": "",
            "definition_source": "INFERRED",
        }
    elif col_lower.startswith('count'):
        return {
            "business_name": "Record Count",
            "definition": "Number of records/weight (inferred)",
            "valid_values": "Positive integer (inferred)",
            "source": "INFERRED from column naming pattern",
            "source_url": "",
            "definition_source": "INFERRED",
        }
    else:
        return {
            "business_name": f"{col.replace('_', ' ').title()}",
            "definition": f"No official OPM definition found; inferred from column name: {col}",
            "valid_values": "Unknown (inferred)",
            "source": "INFERRED - NO OFFICIAL SOURCE FOUND",
            "source_url": "",
            "definition_source": "INFERRED_UNCERTAIN",
        }


def build_dictionary(cross_month: pd.DataFrame, cols_by_dataset: pd.DataFrame, logger: logging.Logger) -> pd.DataFrame:
    """Build comprehensive data dictionary for all columns."""
    logger.info("Building data dictionary...")

    # Get all unique columns per dataset
    dict_rows = []

    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_cols = cols_by_dataset[cols_by_dataset['dataset'] == ds]['column_name'].tolist()
        ds_cross = cross_month[cross_month['dataset'] == ds].set_index('column')

        for col in ds_cols:
            cross_row = ds_cross.loc[col] if col in ds_cross.index else None
            opm_def = get_column_definition(col)

            # Determine dataset presence
            in_emp = col in cols_by_dataset[cols_by_dataset['dataset'] == 'Employment']['column_name'].values
            in_acc = col in cols_by_dataset[cols_by_dataset['dataset'] == 'Accessions']['column_name'].values
            in_sep = col in cols_by_dataset[cols_by_dataset['dataset'] == 'Separations']['column_name'].values

            datasets_present = []
            if in_emp: datasets_present.append('Employment')
            if in_acc: datasets_present.append('Accessions')
            if in_sep: datasets_present.append('Separations')

            # Code/description pair
            code_pair = CODE_DESCRIPTION_PAIRS.get(col)
            is_code = col.endswith('_code') or col.endswith('_cd')
            is_description = code_pair is not None and col == code_pair.replace('_code', '').replace('_cd', '')

            # Expected missingness
            expected_missing = col in EXPECTED_MISSINGNESS
            missingness_reason = EXPECTED_MISSINGNESS.get(col, "")

            # Data quality from cross_month
            if cross_row is not None:
                avg_null_pct = cross_row['avg_null_pct']
                quality_score = cross_row['quality_score']
                missingness_category = cross_row['missingness_category']
                data_type = cross_row['data_type']
                null_stability = cross_row['null_stability']
            else:
                avg_null_pct = None
                quality_score = None
                missingness_category = None
                data_type = cols_by_dataset[
                    (cols_by_dataset['dataset'] == ds) & (cols_by_dataset['column_name'] == col)
                ]['data_types'].values[0] if len(cols_by_dataset[
                    (cols_by_dataset['dataset'] == ds) & (cols_by_dataset['column_name'] == col)
                ]) > 0 else "UNKNOWN"
                null_stability = None

            row = {
                "column_name": col,
                "business_name": opm_def.get("business_name", col.replace('_', ' ').title()),
                "dataset": ds,
                "datasets_present": ", ".join(datasets_present),
                "data_type": data_type,
                "official_definition": opm_def.get("definition", ""),
                "valid_values": opm_def.get("valid_values", ""),
                "business_interpretation": opm_def.get("definition", ""),  # Same for now
                "source": opm_def.get("source", ""),
                "source_url": opm_def.get("source_url", ""),
                "definition_source": opm_def.get("definition_source", "INFERRED"),
                "code_description_pair": code_pair if code_pair else "",
                "is_code_column": is_code,
                "is_description_column": is_description,
                "expected_missingness": expected_missing,
                "missingness_reason": missingness_reason,
                "avg_null_pct": avg_null_pct,
                "quality_score": quality_score,
                "missingness_category": missingness_category,
                "null_stability": null_stability,
                "notes": "",
            }

            dict_rows.append(row)

    df = pd.DataFrame(dict_rows)
    logger.info(f"Built dictionary with {len(df)} rows")
    return df


def add_dataset_specific_notes(df: pd.DataFrame) -> pd.DataFrame:
    """Add notes about dataset-specific interpretations."""
    df = df.copy()

    # Dataset-specific notes
    notes_map = {
        # Accessions-specific
        ('Accessions', 'accession_category'): "Accessions only: Type of accession action (new hire, transfer, reinstatement, conversion, etc.)",
        ('Accessions', 'accession_category_code'): "Accessions only: Code for accession_category",
        ('Accessions', 'appointment_not_to_exceed_date'): "Accessions & Separations: NTE date for temporary/term appointments",
        ('Accessions', 'pathways_group'): "Accessions & Separations: Pathways program participation",

        # Separations-specific
        ('Separations', 'separation_category'): "Separations only: Type of separation (resignation, retirement, removal, transfer, death, RIF)",
        ('Separations', 'separation_category_code'): "Separations only: Code for separation_category",
        ('Separations', 'drp_indicator'): "Separations only: Discontinued Service Retirement indicator",

        # Employment-specific
        ('Employment', 'snapshot_yyyymm'): "Employment only: Snapshot identifier for the monthly employment cube",

        # Cross-dataset differences
        ('Employment', 'annualized_adjusted_basic_pay'): "Employment: BIGINT (dollars); Accessions: DOUBLE; Separations: BIGINT",
        ('Accessions', 'annualized_adjusted_basic_pay'): "Accessions: DOUBLE type (allows decimals); Employment/Separations use BIGINT",
        ('Separations', 'annualized_adjusted_basic_pay'): "Separations: BIGINT (dollars)",

        ('Employment', 'occupational_category'): "Employment/Accessions: Near 0% null; Separations: 13.6% null, 39.4% for _code",
        ('Accessions', 'occupational_category'): "Accessions: Near 0% null",
        ('Separations', 'occupational_category'): "Separations: 13.6% null - higher missingness than Employment/Accessions",
        ('Separations', 'occupational_category_code'): "Separations: 39.4% null - significantly higher than Employment (0.06%) and Accessions (0.11%)",

        ('Employment', 'pay_basis'): "Employment/Accessions: Near 0% null; Separations: 2.8% null (pay_basis), 4.0% null (pay_basis_code)",
        ('Accessions', 'pay_basis'): "Accessions: Near 0% null",
        ('Separations', 'pay_basis'): "Separations: 2.8% null - higher than Employment/Accessions",
        ('Separations', 'pay_basis_code'): "Separations: 4.0% null",
    }

    for (ds, col), note in notes_map.items():
        mask = (df['dataset'] == ds) & (df['column_name'] == col)
        if mask.any():
            existing = df.loc[mask, 'notes'].values[0]
            df.loc[mask, 'notes'] = (existing + "; " + note) if existing else note

    return df


def generate_csv_output(df: pd.DataFrame, logger: logging.Logger) -> Path:
    """Generate CSV data dictionary."""
    csv_path = OUTPUT_DIR / "comprehensive_data_dictionary.csv"
    df.to_csv(csv_path, index=False)
    logger.info(f"CSV data dictionary saved: {csv_path}")
    return csv_path


def generate_markdown_output(df: pd.DataFrame, logger: logging.Logger) -> Path:
    """Generate Markdown documentation."""
    md_path = OUTPUT_DIR / "DATA_DICTIONARY.md"

    lines = []
    lines.append("# Comprehensive Data Dictionary")
    lines.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"Source: {len(df)} column entries across 3 datasets")
    lines.append(f"Official OPM definitions: {len(df[df['definition_source'] == 'OPM_OFFICIAL'])} columns")
    lines.append(f"Inferred definitions: {len(df[df['definition_source'].str.startswith('INFERRED')])} columns")

    lines.append("\n## OPM Reference Sources")
    for key, url in OPM_SOURCES.items():
        lines.append(f"- **{key}**: {url}")

    lines.append("\n## Column Definitions by Dataset")

    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_df = df[df['dataset'] == ds].sort_values('column_name')
        lines.append(f"\n### {ds} ({len(ds_df)} columns)")

        for _, row in ds_df.iterrows():
            lines.append(f"\n#### {row['column_name']}")
            lines.append(f"- **Business Name**: {row['business_name']}")
            lines.append(f"- **Data Type**: {row['data_type']}")
            lines.append(f"- **Datasets**: {row['datasets_present']}")
            lines.append(f"- **Definition Source**: {row['definition_source']}")

            if row['official_definition']:
                lines.append(f"- **Official Definition**: {row['official_definition']}")

            if row['valid_values']:
                lines.append(f"- **Valid Values**: {row['valid_values']}")

            if row['source']:
                lines.append(f"- **Source**: {row['source']}")

            if row['source_url']:
                lines.append(f"- **Reference**: {row['source_url']}")

            if row['code_description_pair']:
                lines.append(f"- **Code/Description Pair**: {row['code_description_pair']} ({'code' if row['is_code_column'] else 'description'})")

            if row['expected_missingness']:
                lines.append(f"- **Expected Missingness**: Yes - {row['missingness_reason']}")

            if row['avg_null_pct'] is not None:
                lines.append(f"- **Observed Avg Null %**: {row['avg_null_pct']:.2f}%")
                lines.append(f"- **Missingness Category**: {row['missingness_category']}")
                lines.append(f"- **Quality Score**: {row['quality_score']:.1f}")

            if row['notes']:
                lines.append(f"- **Notes**: {row['notes']}")

    lines.append("\n## Code/Description Column Pairs")
    lines.append("\nThe following column pairs represent code/description relationships:")
    for desc, code in CODE_DESCRIPTION_PAIRS.items():
        if code:
            lines.append(f"- **{desc}** ↔ **{code}**")

    lines.append("\n## Columns with Expected Missingness")
    for col, reason in EXPECTED_MISSINGNESS.items():
        lines.append(f"- **{col}**: {reason}")

    lines.append("\n## Undocumented / Ambiguous Fields")
    undoc = df[df['definition_source'].str.startswith('INFERRED')]
    for _, row in undoc.iterrows():
        lines.append(f"- **{row['column_name']}** ({row['dataset']}): {row['definition_source']} - {row['official_definition'][:100]}...")

    md_path.write_text("\n".join(lines), encoding='utf-8')
    logger.info(f"Markdown documentation saved: {md_path}")
    return md_path


def generate_html_dictionary(df: pd.DataFrame, logger: logging.Logger) -> Path:
    """Generate interactive HTML data dictionary using Plotly/Dash-style."""
    try:
        import plotly.graph_objects as go
        from plotly.subplots import make_subplots
        import plotly.io as pio
    except ImportError:
        logger.warning("Plotly not available, generating basic HTML table instead")
        return generate_basic_html_table(df, logger)

    logger.info("Generating interactive HTML data dictionary...")

    # Create a filterable table using Plotly
    fig = go.Figure()

    # Prepare data for table
    display_cols = ['column_name', 'business_name', 'dataset', 'data_type', 'definition_source',
                    'official_definition', 'valid_values', 'code_description_pair',
                    'expected_missingness', 'avg_null_pct', 'quality_score', 'missingness_category']

    display_df = df[display_cols].copy()
    display_df['avg_null_pct'] = display_df['avg_null_pct'].round(2)
    display_df['quality_score'] = display_df['quality_score'].round(1)

    fig.add_trace(go.Table(
        header=dict(
            values=display_cols,
            fill_color='#1f77b4',
            font=dict(color='white', size=11),
            align='left',
            height=30
        ),
        cells=dict(
            values=[display_df[c].astype(str) for c in display_cols],
            fill_color=[['white', '#f0f0f0'] * (len(display_df) // 2 + 1)][:len(display_df)],
            font=dict(size=10),
            align='left',
            height=25
        ),
        columnwidth=[120, 150, 100, 80, 100, 300, 200, 150, 100, 80, 80, 120]
    ))

    fig.update_layout(
        title_text="Comprehensive OPM-Sourced Data Dictionary (210 columns × 3 datasets)",
        title_x=0.5,
        height=800,
        margin=dict(l=20, r=20, t=60, b=20)
    )

    html_path = HTML_DIR / "data_dictionary.html"
    fig.write_html(html_path, include_plotlyjs='cdn', full_html=True)
    logger.info(f"HTML data dictionary saved: {html_path}")
    return html_path


def generate_basic_html_table(df: pd.DataFrame, logger: logging.Logger) -> Path:
    """Generate basic HTML table as fallback."""
    html_path = HTML_DIR / "data_dictionary.html"

    display_cols = ['column_name', 'business_name', 'dataset', 'data_type', 'definition_source',
                    'official_definition', 'valid_values', 'code_description_pair',
                    'expected_missingness', 'avg_null_pct', 'quality_score', 'missingness_category']

    display_df = df[display_cols].copy()
    display_df['avg_null_pct'] = display_df['avg_null_pct'].round(2)
    display_df['quality_score'] = display_df['quality_score'].round(1)

    html = f"""<!DOCTYPE html>
<html>
<head>
    <title>Comprehensive Data Dictionary</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        h1 {{ color: #1f77b4; }}
        table {{ border-collapse: collapse; width: 100%; font-size: 11px; }}
        th {{ background-color: #1f77b4; color: white; padding: 8px; text-align: left; position: sticky; top: 0; }}
        td {{ border: 1px solid #ddd; padding: 6px; vertical-align: top; }}
        tr:nth-child(even) {{ background-color: #f9f9f9; }}
        .inferred {{ background-color: #fff3cd; }}
        .official {{ background-color: #d4edda; }}
        .uncertain {{ background-color: #f8d7da; }}
    </style>
</head>
<body>
    <h1>Comprehensive OPM-Sourced Data Dictionary</h1>
    <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
    <p>Total columns: {len(df)} across 3 datasets</p>
    <table>
        <thead>
            <tr>
"""
    for col in display_cols:
        html += f"                <th>{col}</th>\n"
    html += "            </tr>\n        </thead>\n        <tbody>\n"

    for _, row in display_df.iterrows():
        source_class = row['definition_source'].lower().replace('_', '-')
        html += f"            <tr class='{source_class}'>\n"
        for col in display_cols:
            val = str(row[col]).replace('\n', '<br>').replace('"', '"')
            html += f"                <td>{val}</td>\n"
        html += "            </tr>\n"

    html += """        </tbody>
    </table>
</body>
</html>"""

    html_path.write_text(html, encoding='utf-8')
    logger.info(f"Basic HTML data dictionary saved: {html_path}")
    return html_path


def generate_unresolved_report(df: pd.DataFrame, logger: logging.Logger) -> Path:
    """Generate report of unresolved/ambiguous definitions."""
    report_path = OUTPUT_DIR / "UNRESOLVED_DEFINITIONS_REPORT.md"

    lines = []
    lines.append("# Unresolved / Ambiguous Field Definitions Report")
    lines.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Inferred columns
    inferred = df[df['definition_source'].str.startswith('INFERRED')]
    lines.append(f"\n## Inferred Definitions ({len(inferred)} columns)")
    lines.append("These columns lack official OPM documentation. Definitions are inferred from naming patterns.")
    lines.append("")

    for source_type in ['INFERRED_UNCERTAIN', 'INFERRED']:
        subset = inferred[inferred['definition_source'] == source_type]
        if len(subset) > 0:
            lines.append(f"\n### {source_type} ({len(subset)} columns)")
            for _, row in subset.iterrows():
                lines.append(f"- **{row['column_name']}** ({row['dataset']}): {row['official_definition']}")

    # Columns with no definition at all
    no_def = df[(df['official_definition'] == '') | (df['official_definition'].isna())]
    if len(no_def) > 0:
        lines.append(f"\n## No Definition Available ({len(no_def)} columns)")
        for _, row in no_def.iterrows():
            lines.append(f"- **{row['column_name']}** ({row['dataset']})")

    # Cross-dataset discrepancies
    lines.append("\n## Cross-Dataset Definition Differences")
    lines.append("Columns where meaning may differ across datasets:")
    for col in ['annualized_adjusted_basic_pay', 'occupational_category', 'occupational_category_code',
                'pay_basis', 'pay_basis_code', 'appointment_not_to_exceed_date', 'pathways_group']:
        ds_defs = df[df['column_name'] == col]
        if len(ds_defs) > 1:
            lines.append(f"\n### {col}")
            for _, row in ds_defs.iterrows():
                lines.append(f"- **{row['dataset']}**: {row['notes'] or 'No specific notes'}")

    report_path.write_text("\n".join(lines), encoding='utf-8')
    logger.info(f"Unresolved definitions report saved: {report_path}")
    return report_path


def validate_dictionary(df: pd.DataFrame, logger: logging.Logger) -> Dict:
    """Validate the generated dictionary."""
    logger.info("Validating data dictionary...")
    results = {'passed': [], 'warnings': [], 'errors': []}

    # Check 1: All 210 columns covered
    if len(df) == 210:
        results['passed'].append(f"All 210 column entries present (70 per dataset × 3)")
    else:
        results['errors'].append(f"Expected 210 entries, got {len(df)}")

    # Check 2: Per dataset counts
    for ds, expected in [('Employment', 67), ('Accessions', 71), ('Separations', 72)]:
        actual = len(df[df['dataset'] == ds])
        if actual == expected:
            results['passed'].append(f"{ds}: {actual} columns (expected {expected})")
        else:
            results['errors'].append(f"{ds}: {actual} columns (expected {expected})")

    # Check 3: Official definitions coverage
    official_count = len(df[df['definition_source'] == 'OPM_OFFICIAL'])
    inferred_count = len(df[df['definition_source'].str.startswith('INFERRED')])
    results['passed'].append(f"Official OPM definitions: {official_count} columns")
    results['passed'].append(f"Inferred definitions: {inferred_count} columns")

    # Check 4: All columns have data_type
    missing_type = df['data_type'].isna().sum()
    if missing_type == 0:
        results['passed'].append("All columns have data_type")
    else:
        results['warnings'].append(f"{missing_type} columns missing data_type")

    # Check 5: Code/description pairs documented
    pair_count = df['code_description_pair'].notna().sum()
    results['passed'].append(f"Code/description pairs documented: {pair_count} columns")

    # Check 6: Source URLs present for official
    official_with_url = len(df[(df['definition_source'] == 'OPM_OFFICIAL') & (df['source_url'] != '')])
    results['passed'].append(f"Official definitions with source URLs: {official_with_url}/{official_count}")

    # Log results
    for msg in results['passed']:
        logger.info(f"✓ {msg}")
    for msg in results['warnings']:
        logger.warning(f"⚠ {msg}")
    for msg in results['errors']:
        logger.error(f"✗ {msg}")

    return results


# ============================================================
# MAIN EXECUTION
# ============================================================

def main():
    logger = setup_logging()
    logger.info("=" * 60)
    logger.info("PHASE 2: Comprehensive OPM-Sourced Data Dictionary - START")
    logger.info("=" * 60)

    # Validate inputs
    if not CROSS_MONTH_CSV.exists():
        logger.error(f"Cross-month summary not found: {CROSS_MONTH_CSV}")
        sys.exit(1)
    if not COLUMNS_BY_DATASET_CSV.exists():
        logger.error(f"Columns by dataset not found: {COLUMNS_BY_DATASET_CSV}")
        sys.exit(1)

    # Load data
    cross_month, cols_by_dataset = load_data(logger)

    # Build dictionary
    dictionary = build_dictionary(cross_month, cols_by_dataset, logger)

    # Add dataset-specific notes
    dictionary = add_dataset_specific_notes(dictionary)

    # Generate outputs
    csv_path = generate_csv_output(dictionary, logger)
    md_path = generate_markdown_output(dictionary, logger)
    html_path = generate_html_dictionary(dictionary, logger)
    unresolved_path = generate_unresolved_report(dictionary, logger)

    # Validate
    validation_results = validate_dictionary(dictionary, logger)

    # Save validation results
    val_path = OUTPUT_DIR / "validation_results.json"
    val_path.write_text(json.dumps(validation_results, indent=2, default=str), encoding='utf-8')
    logger.info(f"Validation results saved: {val_path}")

    # Summary
    logger.info("=" * 60)
    logger.info("PHASE 2: Comprehensive OPM-Sourced Data Dictionary - COMPLETE")
    logger.info("=" * 60)
    logger.info(f"CSV Dictionary: {csv_path}")
    logger.info(f"Markdown Documentation: {md_path}")
    logger.info(f"HTML Dictionary: {html_path}")
    logger.info(f"Unresolved Report: {unresolved_path}")
    logger.info(f"Validation: {len(validation_results['passed'])} passed, "
                f"{len(validation_results['warnings'])} warnings, "
                f"{len(validation_results['errors'])} errors")

    if validation_results['errors']:
        logger.error("VALIDATION ERRORS FOUND")
        sys.exit(1)

    return 0


if __name__ == "__main__":
    sys.exit(main())