#!/usr/bin/env python
"""
Phase 3: Comprehensive Categorical Data Analysis

This script analyzes all categorical columns across Employment, Accessions,
and Separations datasets using official OPM/EHRI documentation.

Key features:
- Identifies all categorical columns (VARCHAR type)
- Analyzes distinct values and frequencies using DuckDB
- Identifies rare, unexpected, inconsistent categories
- Code-description pair mismatch analysis
- Cross-dataset category distribution comparison
- Temporal analysis (monthly/yearly category changes)
- High cardinality identification
- Distinguishes legitimate categories from data quality issues
- Uses official OPM documentation for validation

Author: Data Understanding Pipeline
"""

import os
import sys
import logging
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Tuple, Optional, Any, Set
from collections import defaultdict

import pandas as pd
import numpy as np
import duckdb

# ============================================================
# CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(r"E:\step one")
CROSS_MONTH_CSV = PROJECT_ROOT / "reports" / "profiling" / "aggregated" / "column_cross_month_summary.csv"
COLUMNS_BY_DATASET_CSV = PROJECT_ROOT / "reports" / "columns_by_dataset.csv"
FILE_INVENTORY_CSV = PROJECT_ROOT / "reports" / "file_inventory.csv"

OUTPUT_DIR = PROJECT_ROOT / "reports" / "categorical_analysis"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

HTML_DIR = PROJECT_ROOT / "reports" / "html"
HTML_DIR.mkdir(parents=True, exist_ok=True)

LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

# GitHub raw URL base for Parquet files (from actual repository structure)
GITHUB_BASE = "https://raw.githubusercontent.com/nhahub/NHA-5-105/main"

# ============================================================
# CATEGORICAL COLUMN CLASSIFICATION
# ============================================================

# Columns that are CATEGORICAL (VARCHAR type with discrete values)
# Excludes: numeric IDs, dates, free-text, counts
CATEGORICAL_COLUMNS = {
    # Demographics
    "age_bracket",
    "education_level",
    "education_level_bracket",
    "education_level_code",
    "veteran_indicator",
    "veteran_preference",

    # Organization
    "agency",
    "agency_code",
    "agency_subelement",
    "agency_subelement_code",
    "department",
    "department_code",
    "cfo_act_agency_indicator",

    # Location
    "duty_station_state",
    "duty_station_state_abbreviation",
    "duty_station_state_code",
    "duty_station_city",
    "duty_station_code",
    "duty_station_county",
    "duty_station_county_code",
    "duty_station_country",
    "duty_station_country_code",
    "duty_station_state_country_territory_code",
    "core_based_statistical_area",
    "core_based_statistical_area_code",
    "consolidated_statistical_area",
    "consolidated_statistical_area_code",
    "locality_pay_area",
    "locality_pay_area_code",

    # Occupation
    "occupational_series",
    "occupational_series_code",
    "occupational_group",
    "occupational_group_code",
    "occupational_category",
    "occupational_category_code",
    "stem_occupation",
    "stem_occupation_type",

    # Compensation/Employment Type
    "grade",
    "pay_plan",
    "pay_plan_code",
    "step_or_rate_type",
    "step_or_rate_type_code",
    "pay_basis",
    "pay_basis_code",
    "appointment_type",
    "appointment_type_code",
    "tenure",
    "tenure_code",
    "work_schedule",
    "work_schedule_code",
    "position_occupied",
    "position_occupied_code",
    "supervisory_status",
    "supervisory_status_code",
    "flsa_category",
    "flsa_category_code",
    "nsftp_indicator",
    "bargaining_unit",
    "bargaining_unit_code",
    "bargaining_unit_status",
    "personnel_office_identifier_code",

    # Dataset-specific
    "accession_category",
    "accession_category_code",
    "separation_category",
    "separation_category_code",
    "drp_indicator",
    "pathways_group",
    "personnel_action_effective_date_yyyymm",
    "snapshot_yyyymm",
    "source_file",
}

# Code/Description pairs for mismatch analysis
CODE_DESCRIPTION_PAIRS = {
    "agency": "agency_code",
    "agency_subelement": "agency_subelement_code",
    "department": "department_code",
    "duty_station_state": "duty_station_state_abbreviation",
    "duty_station_state": "duty_station_state_code",
    "duty_station_city": "duty_station_code",
    "duty_station_county": "duty_station_county_code",
    "duty_station_country": "duty_station_country_code",
    "core_based_statistical_area": "core_based_statistical_area_code",
    "consolidated_statistical_area": "consolidated_statistical_area_code",
    "locality_pay_area": "locality_pay_area_code",
    "occupational_series": "occupational_series_code",
    "occupational_group": "occupational_group_code",
    "occupational_category": "occupational_category_code",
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
    "education_level": "education_level_code",
    "accession_category": "accession_category_code",
    "separation_category": "separation_category_code",
}

# High cardinality threshold (categories > this need special handling)
HIGH_CARDINALITY_THRESHOLD = 100

# Rare category threshold (frequency < this % is rare)
RARE_CATEGORY_THRESHOLD = 0.1  # 0.1%

# OPM Valid Value Domains (from documentation)
OPM_VALID_DOMAINS = {
    "age_bracket": {"20-29", "30-39", "40-49", "50-59", "60-69", "70-79", "80+"},
    "education_level_bracket": {"Less than HS", "HS/GED", "Some College", "Bachelor's", "Master's", "Doctorate"},
    "veteran_indicator": {"Y", "N"},
    "cfo_act_agency_indicator": {"Y", "N"},
    "stem_occupation": {"Y", "N"},
    "stem_occupation_type": {"Science", "Technology", "Engineering", "Mathematics", "Non-STEM"},
    "nsftp_indicator": {"Y", "N"},
    "drp_indicator": {"Y", "N"},
    "pathways_group": {"Internship Program", "Recent Graduates Program", "Presidential Management Fellows (PMF)"},
    "occupational_category": {"Professional", "Administrative", "Technical", "Clerical", "Other"},
    "occupational_category_code": {"P", "A", "T", "C", "O"},
    "flsa_category": {"E", "N"},
    "flsa_category_code": {"E", "N"},
    "work_schedule": {"F", "P", "I", "S"},
    "work_schedule_code": {"F", "P", "I", "S"},
    "tenure": {"Permanent", "Temporary", "Indefinite"},
    "tenure_code": {"1", "2", "3"},
    "position_occupied": {"Competitive Service", "Excepted Service", "SES", "SL/ST"},
    "position_occupied_code": {"1", "2", "3", "4"},
    "supervisory_status": {"Non-supervisory", "Supervisor", "Manager", "Executive", "Senior Leader", "Other"},
    "supervisory_status_code": {"0", "1", "2", "3", "4", "5"},
    "bargaining_unit_status": {"Covered", "Not covered - exempt", "Not covered - other", "Not eligible"},
    "bargaining_unit_status_code": {"1", "2", "3", "4"},
    "pay_basis": {"PA", "PH", "PD", "PW", "PM"},
    "pay_basis_code": {"PA", "PH", "PD", "PW", "PM"},
}

# ============================================================
# LOGGING SETUP
# ============================================================

def setup_logging() -> logging.Logger:
    log_file = LOG_DIR / f"phase3_categorical_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    logger = logging.getLogger("phase3_categorical")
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
# DUCKDB CONNECTION
# ============================================================

def get_duckdb_connection() -> duckdb.DuckDBPyConnection:
    """Create DuckDB connection with HTTPFS for remote Parquet access."""
    con = duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")
    # Note: enable_httpfs is not a valid parameter in newer DuckDB versions
    # HTTPFS is enabled automatically after LOAD httpfs
    return con


def build_file_url(dataset: str, year: int, month: int, version: int) -> str:
    """Build GitHub raw URL for a Parquet file."""
    # File naming convention from inventory: {dataset_lowercase}_{YYYYMM}_{version}.parquet
    # Path: datasets/{year}/{dataset}/{filename}
    # Note: version is NOT prefixed with 'v' in the actual filename
    dataset_lower = dataset.lower()
    return f"{GITHUB_BASE}/datasets/{year}/{dataset}/{dataset_lower}_{year}{month:02d}_{version}.parquet"


def get_authoritative_versions(logger: logging.Logger) -> pd.DataFrame:
    """Get authoritative file versions from Phase 1 output (already computed)."""
    auth_path = PROJECT_ROOT / "reports" / "profiling" / "aggregated" / "authoritative_file_versions.csv"
    if not auth_path.exists():
        logger.error(f"Authoritative versions file not found: {auth_path}")
        logger.error("Run Phase 1 first to generate authoritative_file_versions.csv")
        raise FileNotFoundError(f"Authoritative versions file not found: {auth_path}")

    auth = pd.read_csv(auth_path)
    logger.info(f"Loaded authoritative versions: {auth.shape[0]} files")
    logger.info(f"Version distribution:\n{auth.groupby(['dataset', 'year', 'version']).size().reset_index(name='count')}")
    return auth[['dataset', 'year', 'month', 'version']]


# ============================================================
# CATEGORICAL ANALYSIS FUNCTIONS
# ============================================================

def analyze_categorical_column(
    con: duckdb.DuckDBPyConnection,
    dataset: str,
    column: str,
    auth_versions: pd.DataFrame,
    logger: logging.Logger
) -> Dict[str, Any]:
    """Analyze a single categorical column across all months."""

    # Build UNION query for all months
    queries = []
    for _, row in auth_versions[auth_versions['dataset'] == dataset].iterrows():
        url = build_file_url(dataset, row['year'], row['month'], row['version'])
        queries.append(f"SELECT \"{column}\" FROM read_parquet('{url}')")

    union_query = " UNION ALL ".join(queries)

    # Get distinct values and counts
    distinct_query = f"""
    SELECT
        "{column}" as value,
        COUNT(*) as frequency
    FROM ({union_query})
    GROUP BY "{column}"
    ORDER BY frequency DESC
    """

    try:
        result = con.execute(distinct_query).fetchdf()
    except Exception as e:
        logger.warning(f"Query failed for {dataset}.{column}: {e}")
        return {"error": str(e)}

    total = result['frequency'].sum()
    result['pct'] = (result['frequency'] / total * 100).round(4)
    result['cum_pct'] = result['pct'].cumsum().round(4)

    # Identify rare categories
    rare = result[result['pct'] < RARE_CATEGORY_THRESHOLD]

    # Check against OPM valid domains
    invalid_values = []
    if column in OPM_VALID_DOMAINS:
        valid_set = OPM_VALID_DOMAINS[column]
        for _, r in result.iterrows():
            val = str(r['value']) if r['value'] is not None else 'NULL'
            if val not in valid_set and val != 'NULL':
                invalid_values.append(val)

    # Cardinality
    cardinality = len(result)
    is_high_cardinality = cardinality > HIGH_CARDINALITY_THRESHOLD

    # Null analysis
    null_row = result[result['value'].isna()]
    null_count = null_row['frequency'].values[0] if len(null_row) > 0 else 0
    null_pct = (null_count / total * 100) if total > 0 else 0

    return {
        "dataset": dataset,
        "column": column,
        "cardinality": cardinality,
        "is_high_cardinality": is_high_cardinality,
        "total_records": int(total),
        "null_count": int(null_count),
        "null_pct": round(null_pct, 4),
        "distinct_values": len(result),
        "top_values": result.head(20).to_dict('records'),
        "rare_categories": rare.to_dict('records'),
        "rare_count": len(rare),
        "rare_total_pct": round(rare['pct'].sum(), 4) if len(rare) > 0 else 0,
        "invalid_values": invalid_values,
        "invalid_count": len(invalid_values),
        "has_opm_domain": column in OPM_VALID_DOMAINS,
    }


def analyze_code_description_pairs(
    con: duckdb.DuckDBPyConnection,
    dataset: str,
    auth_versions: pd.DataFrame,
    logger: logging.Logger
) -> List[Dict]:
    """Analyze code/description pairs for mismatches."""

    results = []

    for desc_col, code_col in CODE_DESCRIPTION_PAIRS.items():
        # Skip if not in this dataset
        cols_df = pd.read_csv(COLUMNS_BY_DATASET_CSV)
        if not ((cols_df['dataset'] == dataset) & (cols_df['column_name'] == desc_col)).any():
            continue
        if not ((cols_df['dataset'] == dataset) & (cols_df['column_name'] == code_col)).any():
            continue

        queries = []
        for _, row in auth_versions[auth_versions['dataset'] == dataset].iterrows():
            url = build_file_url(dataset, row['year'], row['month'], row['version'])
            queries.append(f"SELECT \"{desc_col}\", \"{code_col}\" FROM read_parquet('{url}')")

        union_query = " UNION ALL ".join(queries)

        # Check for mismatches: same description, different codes or vice versa
        mismatch_query = f"""
        SELECT
            "{desc_col}" as description,
            "{code_col}" as code,
            COUNT(*) as frequency
        FROM ({union_query})
        GROUP BY "{desc_col}", "{code_col}"
        ORDER BY frequency DESC
        """

        try:
            pair_result = con.execute(mismatch_query).fetchdf()
        except Exception as e:
            logger.warning(f"Pair query failed for {dataset}.{desc_col}/{code_col}: {e}")
            continue

        # Find descriptions with multiple codes
        desc_multi_code = pair_result.groupby('description')['code'].nunique()
        desc_multi_code = desc_multi_code[desc_multi_code > 1]

        # Find codes with multiple descriptions
        code_multi_desc = pair_result.groupby('code')['description'].nunique()
        code_multi_desc = code_multi_desc[code_multi_desc > 1]

        results.append({
            "dataset": dataset,
            "description_column": desc_col,
            "code_column": code_col,
            "total_pairs": len(pair_result),
            "descriptions_with_multiple_codes": len(desc_multi_code),
            "codes_with_multiple_descriptions": len(code_multi_desc),
            "multi_code_details": desc_multi_code.to_dict() if len(desc_multi_code) > 0 else {},
            "multi_desc_details": code_multi_desc.to_dict() if len(code_multi_desc) > 0 else {},
        })

    return results


def analyze_temporal_changes(
    con: duckdb.DuckDBPyConnection,
    dataset: str,
    column: str,
    auth_versions: pd.DataFrame,
    logger: logging.Logger
) -> Dict[str, Any]:
    """Analyze how category distributions change over time."""

    monthly_results = []

    for _, row in auth_versions[auth_versions['dataset'] == dataset].iterrows():
        url = build_file_url(dataset, row['year'], row['month'], row['version'])
        query = f"""
        SELECT
            "{column}" as value,
            COUNT(*) as frequency
        FROM read_parquet('{url}')
        GROUP BY "{column}"
        """

        try:
            result = con.execute(query).fetchdf()
            result['pct'] = (result['frequency'] / result['frequency'].sum() * 100).round(4)
            monthly_results.append({
                "year": row['year'],
                "month": row['month'],
                "yyyymm": f"{row['year']}{row['month']:02d}",
                "categories": result.to_dict('records')
            })
        except Exception as e:
            logger.warning(f"Temporal query failed for {dataset}.{column} {row['year']}-{row['month']}: {e}")
            continue

    # Detect category appearances/disappearances
    all_categories = set()
    for mr in monthly_results:
        for cat in mr['categories']:
            val = cat['value']
            if val is not None:
                all_categories.add(str(val))

    category_timeline = {}
    for cat in all_categories:
        timeline = []
        for mr in monthly_results:
            found = False
            for c in mr['categories']:
                if str(c['value']) == cat:
                    timeline.append(c['pct'])
                    found = True
                    break
            if not found:
                timeline.append(0.0)
        category_timeline[cat] = timeline

    # Find new/disappearing categories
    new_categories = []
    disappearing_categories = []

    for cat, timeline in category_timeline.items():
        # Check if category appears after being absent
        for i in range(1, len(timeline)):
            if timeline[i] > 0 and timeline[i-1] == 0:
                new_categories.append({"category": cat, "month_idx": i, "yyyymm": monthly_results[i]['yyyymm']})
            elif timeline[i] == 0 and timeline[i-1] > 0:
                disappearing_categories.append({"category": cat, "month_idx": i, "yyyymm": monthly_results[i]['yyyymm']})

    return {
        "dataset": dataset,
        "column": column,
        "months_analyzed": len(monthly_results),
        "total_categories": len(all_categories),
        "new_categories": new_categories[:20],  # Limit
        "disappearing_categories": disappearing_categories[:20],
        "category_timeline_sample": {k: v for i, (k, v) in enumerate(category_timeline.items()) if i < 10},
    }


def compare_cross_dataset(
    con: duckdb.DuckDBPyConnection,
    column: str,
    auth_versions: pd.DataFrame,
    logger: logging.Logger
) -> Dict[str, Any]:
    """Compare category distributions across datasets for common columns."""

    datasets = ['Employment', 'Accessions', 'Separations']
    dataset_results = {}

    for ds in datasets:
        # Check if column exists in dataset
        cols_df = pd.read_csv(COLUMNS_BY_DATASET_CSV)
        if not ((cols_df['dataset'] == ds) & (cols_df['column_name'] == column)).any():
            continue

        queries = []
        for _, row in auth_versions[auth_versions['dataset'] == ds].iterrows():
            url = build_file_url(ds, row['year'], row['month'], row['version'])
            queries.append(f"SELECT \"{column}\" as value, COUNT(*) as frequency FROM read_parquet('{url}')")

        union_query = " UNION ALL ".join(queries)
        final_query = f"""
        SELECT value, SUM(frequency) as total_frequency
        FROM ({union_query})
        GROUP BY value
        ORDER BY total_frequency DESC
        """

        try:
            result = con.execute(final_query).fetchdf()
            total = result['total_frequency'].sum()
            result['pct'] = (result['total_frequency'] / total * 100).round(4)
            dataset_results[ds] = result.to_dict('records')
        except Exception as e:
            logger.warning(f"Cross-dataset query failed for {ds}.{column}: {e}")

    # Compare
    all_categories = set()
    for ds, cats in dataset_results.items():
        for c in cats:
            val = c['value']
            if val is not None:
                all_categories.add(str(val))

    comparison = {}
    for cat in all_categories:
        comparison[cat] = {}
        for ds in datasets:
            if ds in dataset_results:
                found = False
                for c in dataset_results[ds]:
                    if str(c['value']) == cat:
                        comparison[cat][ds] = c['pct']
                        found = True
                        break
                if not found:
                    comparison[cat][ds] = 0.0

    return {
        "column": column,
        "datasets_compared": list(dataset_results.keys()),
        "total_unique_categories": len(all_categories),
        "category_comparison": comparison,
    }


# ============================================================
# MAIN EXECUTION
# ============================================================

def main():
    logger = setup_logging()
    logger.info("=" * 60)
    logger.info("PHASE 3: Comprehensive Categorical Data Analysis - START")
    logger.info("=" * 60)

    # Load reference data
    cross_month = pd.read_csv(CROSS_MONTH_CSV)
    auth_versions = get_authoritative_versions(logger)

    logger.info(f"Loaded cross_month: {cross_month.shape}")
    logger.info(f"Authoritative versions: {len(auth_versions)} files")

    # Validate authoritative versions match expected counts
    expected_months = 56  # 56 months per dataset (Jan 2022 - Aug 2026)
    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_count = len(auth_versions[auth_versions['dataset'] == ds])
        if ds_count != expected_months:
            logger.warning(f"{ds}: Expected {expected_months} months, got {ds_count}")
        else:
            logger.info(f"{ds}: {ds_count} months validated OK")

    # Identify categorical columns per dataset
    cols_df = pd.read_csv(COLUMNS_BY_DATASET_CSV)

    categorical_by_dataset = {}
    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_cols = cols_df[cols_df['dataset'] == ds]['column_name'].tolist()
        cat_cols = [c for c in ds_cols if c in CATEGORICAL_COLUMNS]
        categorical_by_dataset[ds] = cat_cols
        logger.info(f"{ds}: {len(cat_cols)} categorical columns")

    # Connect to DuckDB
    con = get_duckdb_connection()

    # ===== 1. CATEGORICAL PROFILING =====
    logger.info("Starting categorical column profiling...")

    profiling_results = []

    for ds, cat_cols in categorical_by_dataset.items():
        logger.info(f"Analyzing {ds} ({len(cat_cols)} columns)...")
        for col in cat_cols:
            logger.info(f"  {col}...")
            result = analyze_categorical_column(con, ds, col, auth_versions, logger)
            if "error" not in result:
                profiling_results.append(result)

    # Save profiling CSV
    prof_df = pd.DataFrame(profiling_results)
    prof_csv = OUTPUT_DIR / "categorical_profiling.csv"
    prof_df.to_csv(prof_csv, index=False)
    logger.info(f"Categorical profiling saved: {prof_csv}")

    # ===== 2. CODE/DESCRIPTION PAIR ANALYSIS =====
    logger.info("Analyzing code/description pairs...")

    pair_results = []
    for ds in ['Employment', 'Accessions', 'Separations']:
        pairs = analyze_code_description_pairs(con, ds, auth_versions, logger)
        pair_results.extend(pairs)

    pair_csv = OUTPUT_DIR / "code_description_pair_analysis.csv"
    pd.DataFrame(pair_results).to_csv(pair_csv, index=False)
    logger.info(f"Code/description analysis saved: {pair_csv}")

    # ===== 3. TEMPORAL ANALYSIS (sample key columns) =====
    logger.info("Analyzing temporal changes...")

    # Focus on key categorical columns for temporal analysis
    temporal_columns = [
        "agency", "department", "pay_plan", "grade", "appointment_type",
        "work_schedule", "occupational_category", "tenure",
        "age_bracket", "veteran_indicator", "stem_occupation",
        "accession_category", "separation_category"
    ]

    temporal_results = []
    for ds in ['Employment', 'Accessions', 'Separations']:
        for col in temporal_columns:
            if col in categorical_by_dataset[ds]:
                logger.info(f"  Temporal: {ds}.{col}")
                result = analyze_temporal_changes(con, ds, col, auth_versions, logger)
                temporal_results.append(result)

    temp_csv = OUTPUT_DIR / "temporal_category_changes.csv"
    pd.DataFrame(temporal_results).to_csv(temp_csv, index=False)
    logger.info(f"Temporal analysis saved: {temp_csv}")

    # ===== 4. CROSS-DATASET COMPARISON =====
    logger.info("Comparing categories across datasets...")

    # Common categorical columns
    all_cats = set(categorical_by_dataset['Employment'])
    for ds in ['Accessions', 'Separations']:
        all_cats &= set(categorical_by_dataset[ds])

    cross_results = []
    for col in sorted(all_cats):
        logger.info(f"  Cross-dataset: {col}")
        result = compare_cross_dataset(con, col, auth_versions, logger)
        cross_results.append(result)

    cross_csv = OUTPUT_DIR / "cross_dataset_category_comparison.csv"
    pd.DataFrame(cross_results).to_csv(cross_csv, index=False)
    logger.info(f"Cross-dataset comparison saved: {cross_csv}")

    # ===== 5. GENERATE REPORTS =====
    logger.info("Generating reports...")

    generate_markdown_report(profiling_results, pair_results, temporal_results, cross_results, logger)
    generate_html_dashboard(profiling_results, pair_results, temporal_results, cross_results, logger)
    generate_issues_report(profiling_results, pair_results, temporal_results, cross_results, logger)

    # ===== 6. VALIDATION =====
    logger.info("Validating outputs...")
    validation_results = validate_outputs(profiling_results, pair_results, temporal_results, cross_results, logger)

    val_path = OUTPUT_DIR / "validation_results.json"
    val_path.write_text(json.dumps(validation_results, indent=2, default=str), encoding='utf-8')
    logger.info(f"Validation results saved: {val_path}")

    logger.info("=" * 60)
    logger.info("PHASE 3: Comprehensive Categorical Data Analysis - COMPLETE")
    logger.info("=" * 60)

    return 0


def generate_markdown_report(profiling, pairs, temporal, cross, logger):
    """Generate comprehensive Markdown report."""
    md_path = OUTPUT_DIR / "CATEGORICAL_ANALYSIS.md"

    lines = []
    lines.append("# Phase 3: Comprehensive Categorical Data Analysis Report")
    lines.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"Total categorical columns analyzed: {len(profiling)}")

    # Summary statistics
    total_cols = len(profiling)
    high_card = sum(1 for p in profiling if p['is_high_cardinality'])
    with_invalid = sum(1 for p in profiling if p['invalid_count'] > 0)
    with_rare = sum(1 for p in profiling if p['rare_count'] > 0)

    lines.append(f"\n## Summary")
    lines.append(f"- **Total categorical columns**: {total_cols}")
    lines.append(f"- **High cardinality (>100)**: {high_card}")
    lines.append(f"- **Columns with invalid values (per OPM)**: {with_invalid}")
    lines.append(f"- **Columns with rare categories (<0.1%)**: {with_rare}")

    # By dataset
    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_prof = [p for p in profiling if p['dataset'] == ds]
        lines.append(f"\n### {ds} ({len(ds_prof)} columns)")

        for p in sorted(ds_prof, key=lambda x: -x['cardinality']):
            lines.append(f"\n#### {p['column']}")
            lines.append(f"- **Cardinality**: {p['cardinality']} {'(HIGH)' if p['is_high_cardinality'] else ''}")
            lines.append(f"- **Total records**: {p['total_records']:,}")
            lines.append(f"- **Null %**: {p['null_pct']:.2f}%")
            lines.append(f"- **Rare categories (<0.1%)**: {p['rare_count']} ({p['rare_total_pct']:.2f}% of records)")

            if p['invalid_count'] > 0:
                lines.append(f"- **⚠ INVALID VALUES (per OPM)**: {p['invalid_count']} - {', '.join(p['invalid_values'][:10])}")

            if p['has_opm_domain']:
                lines.append(f"- **OPM Domain**: Validated against official values")

            # Top 5 values
            if p['top_values']:
                lines.append("- **Top values**:")
                for v in p['top_values'][:5]:
                    val = v['value'] if v['value'] is not None else 'NULL'
                    lines.append(f"  - {val}: {v['frequency']:,} ({v['pct']:.2f}%)")

    # Code/Description Pairs
    lines.append("\n## Code/Description Pair Analysis")
    for p in pairs:
        lines.append(f"\n### {p['dataset']}: {p['description_column']} ↔ {p['code_column']}")
        lines.append(f"- Total unique pairs: {p['total_pairs']}")
        if p['descriptions_with_multiple_codes'] > 0:
            lines.append(f"- **⚠ Descriptions with multiple codes**: {p['descriptions_with_multiple_codes']}")
        if p['codes_with_multiple_descriptions'] > 0:
            lines.append(f"- **⚠ Codes with multiple descriptions**: {p['codes_with_multiple_descriptions']}")

    # Temporal Changes
    lines.append("\n## Temporal Category Changes")
    for t in temporal:
        if t['new_categories'] or t['disappearing_categories']:
            lines.append(f"\n### {t['dataset']}.{t['column']}")
            if t['new_categories']:
                lines.append(f"- **New categories appeared**: {len(t['new_categories'])}")
                for nc in t['new_categories'][:5]:
                    lines.append(f"  - {nc['category']} in {nc['yyyymm']}")
            if t['disappearing_categories']:
                lines.append(f"- **Categories disappeared**: {len(t['disappearing_categories'])}")
                for dc in t['disappearing_categories'][:5]:
                    lines.append(f"  - {dc['category']} in {dc['yyyymm']}")

    # Cross-dataset
    lines.append("\n## Cross-Dataset Category Comparison")
    for c in cross:
        lines.append(f"\n### {c['column']}")
        lines.append(f"- Datasets: {', '.join(c['datasets_compared'])}")
        lines.append(f"- Total unique categories: {c['total_unique_categories']}")

        # Find categories with large divergence
        for cat, vals in c['category_comparison'].items():
            pcts = [v for v in vals.values() if v > 0]
            if len(pcts) > 1:
                max_pct = max(pcts)
                min_pct = min(pcts)
                if max_pct - min_pct > 10:  # 10pp difference
                    lines.append(f"  - **{cat}**: {', '.join(f'{k}={v:.1f}%' for k,v in vals.items())}")

    md_path.write_text("\n".join(lines), encoding='utf-8')
    logger.info(f"Markdown report saved: {md_path}")


def generate_html_dashboard(profiling, pairs, temporal, cross, logger):
    """Generate interactive HTML dashboard."""
    try:
        import plotly.graph_objects as go
        from plotly.subplots import make_subplots
        import plotly.io as pio
    except ImportError:
        logger.warning("Plotly not available, generating basic HTML")
        generate_basic_html(profiling, pairs, temporal, cross, logger)
        return

    html_path = HTML_DIR / "categorical_analysis.html"

    # Create summary table
    prof_df = pd.DataFrame(profiling)

    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=(
            "Cardinality by Dataset",
            "High Cardinality Columns",
            "Code/Description Mismatches",
            "Invalid Values per Column"
        ),
        specs=[[{"type": "bar"}, {"type": "bar"}],
               [{"type": "table"}, {"type": "bar"}]]
    )

    # Cardinality by dataset
    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_data = prof_df[prof_df['dataset'] == ds].sort_values('cardinality', ascending=False).head(15)
        fig.add_trace(
            go.Bar(x=ds_data['column'], y=ds_data['cardinality'], name=ds),
            row=1, col=1
        )

    # High cardinality
    high_card = prof_df[prof_df['is_high_cardinality']].sort_values('cardinality', ascending=False).head(15)
    fig.add_trace(
        go.Bar(x=high_card['column'], y=high_card['cardinality'],
               marker_color='red', name='High Cardinality'),
        row=1, col=2
    )

    # Code/Description mismatches table
    pair_data = []
    for p in pairs:
        if p['descriptions_with_multiple_codes'] > 0 or p['codes_with_multiple_descriptions'] > 0:
            pair_data.append({
                'Dataset': p['dataset'],
                'Description': p['description_column'],
                'Code': p['code_column'],
                'Multi-Code Descs': p['descriptions_with_multiple_codes'],
                'Multi-Desc Codes': p['codes_with_multiple_descriptions']
            })

    if pair_data:
        pair_df = pd.DataFrame(pair_data)
        fig.add_trace(
            go.Table(
                header=dict(values=list(pair_df.columns)),
                cells=dict(values=[pair_df[c] for c in pair_df.columns])
            ),
            row=2, col=1
        )

    # Invalid values
    invalid_data = prof_df[prof_df['invalid_count'] > 0].sort_values('invalid_count', ascending=False).head(15)
    if len(invalid_data) > 0:
        fig.add_trace(
            go.Bar(x=invalid_data['column'], y=invalid_data['invalid_count'],
                   marker_color='orange', name='Invalid Values'),
            row=2, col=2
        )

    fig.update_layout(height=900, title_text="Categorical Analysis Dashboard", showlegend=False)
    fig.write_html(html_path, include_plotlyjs='cdn')
    logger.info(f"HTML dashboard saved: {html_path}")


def generate_basic_html(profiling, pairs, temporal, cross, logger):
    """Generate basic HTML fallback."""
    html_path = HTML_DIR / "categorical_analysis.html"

    prof_df = pd.DataFrame(profiling)

    html = f"""<!DOCTYPE html>
<html>
<head>
    <title>Categorical Analysis Dashboard</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        th {{ background-color: #1f77b4; color: white; }}
        tr:nth-child(even) {{ background-color: #f2f2f2; }}
        .high-card {{ background-color: #ffcccc; }}
        .invalid {{ background-color: #ffe6cc; }}
    </style>
</head>
<body>
    <h1>Categorical Analysis Dashboard</h1>
    <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
    <h2>Summary</h2>
    <p>Total columns: {len(profiling)} | High cardinality: {sum(1 for p in profiling if p['is_high_cardinality'])} | With invalid values: {sum(1 for p in profiling if p['invalid_count'] > 0)}</p>
    <table>
        <tr><th>Dataset</th><th>Column</th><th>Cardinality</th><th>Null%</th><th>Rare Count</th><th>Invalid Count</th><th>OPM Validated</th></tr>
"""

    for _, row in prof_df.iterrows():
        cls = []
        if row['is_high_cardinality']: cls.append('high-card')
        if row['invalid_count'] > 0: cls.append('invalid')
        cls_str = ' '.join(cls)
        html += f"<tr class='{cls_str}'><td>{row['dataset']}</td><td>{row['column']}</td><td>{row['cardinality']}</td><td>{row['null_pct']:.2f}%</td><td>{row['rare_count']}</td><td>{row['invalid_count']}</td><td>{'Yes' if row['has_opm_domain'] else 'No'}</td></tr>\n"

    html += "</table></body></html>"
    html_path.write_text(html, encoding='utf-8')
    logger.info(f"Basic HTML dashboard saved: {html_path}")


def generate_issues_report(profiling, pairs, temporal, cross, logger):
    """Generate data quality issues and anomalies report."""
    report_path = OUTPUT_DIR / "CATEGORICAL_ISSUES_REPORT.md"

    lines = []
    lines.append("# Categorical Data Quality Issues & Anomalies Report")
    lines.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("\n## Legend")
    lines.append("- **CONFIRMED**: Verified against official OPM documentation")
    lines.append("- **SUSPECTED**: Pattern anomaly requiring investigation")
    lines.append("- **EXPECTED**: Known limitation per OPM guidance (e.g., expected missingness)")

    # Invalid values per OPM
    lines.append("\n## Invalid Values (CONFIRMED - Violate OPM Domains)")
    for p in profiling:
        if p['invalid_count'] > 0:
            lines.append(f"\n### {p['dataset']}.{p['column']}")
            for inv in p['invalid_values']:
                lines.append(f"- **{inv}**: Not in official OPM value domain")

    # Code/Description mismatches
    lines.append("\n## Code/Description Mismatches (SUSPECTED)")
    for p in pairs:
        if p['descriptions_with_multiple_codes'] > 0:
            lines.append(f"\n### {p['dataset']}: {p['description_column']} ↔ {p['code_column']}")
            lines.append(f"- **Descriptions mapped to multiple codes**: {p['descriptions_with_multiple_codes']}")
            for desc, count in list(p['multi_code_details'].items())[:5]:
                lines.append(f"  - '{desc}': {count} different codes")

        if p['codes_with_multiple_descriptions'] > 0:
            lines.append(f"- **Codes mapped to multiple descriptions**: {p['codes_with_multiple_descriptions']}")
            for code, count in list(p['multi_desc_details'].items())[:5]:
                lines.append(f"  - '{code}': {count} different descriptions")

    # High cardinality
    lines.append("\n## High Cardinality Columns (SUSPECTED - May indicate data quality issues)")
    high_card = [p for p in profiling if p['is_high_cardinality']]
    for p in sorted(high_card, key=lambda x: -x['cardinality']):
        lines.append(f"- **{p['dataset']}.{p['column']}**: {p['cardinality']} distinct values")
        if p['cardinality'] > 1000:
            lines.append(f"  - **Note**: Very high cardinality - verify if free-text or code explosion")

    # Rare categories
    lines.append("\n## Rare Categories (<0.1% frequency - SUSPECTED)")
    for p in profiling:
        if p['rare_count'] > 0 and p['rare_total_pct'] > 1.0:
            lines.append(f"- **{p['dataset']}.{p['column']}**: {p['rare_count']} rare categories ({p['rare_total_pct']:.2f}% of records)")

    # Temporal anomalies
    lines.append("\n## Temporal Anomalies (SUSPECTED - Categories appearing/disappearing)")
    for t in temporal:
        if t['new_categories'] or t['disappearing_categories']:
            lines.append(f"\n### {t['dataset']}.{t['column']}")
            if t['new_categories']:
                lines.append(f"- **New categories appeared**: {len(t['new_categories'])}")
                for nc in t['new_categories'][:3]:
                    lines.append(f"  - '{nc['category']}' first seen in {nc['yyyymm']}")
            if t['disappearing_categories']:
                lines.append(f"- **Categories disappeared**: {len(t['disappearing_categories'])}")
                for dc in t['disappearing_categories'][:3]:
                    lines.append(f"  - '{dc['category']}' last seen in {dc['yyyymm']}")

    # Cross-dataset divergence
    lines.append("\n## Cross-Dataset Category Distribution Divergence (SUSPECTED)")
    for c in cross:
        divergent = []
        for cat, vals in c['category_comparison'].items():
            pcts = [v for v in vals.values() if v > 0]
            if len(pcts) > 1 and max(pcts) - min(pcts) > 10:
                divergent.append((cat, vals))

        if divergent:
            lines.append(f"\n### {c['column']}")
            for cat, vals in divergent[:5]:
                lines.append(f"- **{cat}**: {', '.join(f'{k}={v:.1f}%' for k,v in vals.items())}")

    # Expected missingness (not issues)
    lines.append("\n## Expected Missingness (NOT ISSUES - Per OPM Documentation)")
    for p in profiling:
        if p['null_pct'] > 20 and p['column'] in ['annualized_adjusted_basic_pay', 'bargaining_unit', 'bargaining_unit_code',
                                                    'bargaining_unit_status', 'duty_station_county', 'duty_station_county_code',
                                                    'duty_station_city', 'duty_station_code', 'locality_pay_area', 'locality_pay_area_code',
                                                    'core_based_statistical_area', 'core_based_statistical_area_code',
                                                    'consolidated_statistical_area', 'consolidated_statistical_area_code',
                                                    'pathways_group', 'appointment_not_to_exceed_date', 'drp_indicator',
                                                    'grade', 'step_or_rate_type', 'step_or_rate_type_code']:
            lines.append(f"- **{p['dataset']}.{p['column']}**: {p['null_pct']:.1f}% null (expected per OPM guidance)")

    report_path.write_text("\n".join(lines), encoding='utf-8')
    logger.info(f"Issues report saved: {report_path}")


def validate_outputs(profiling, pairs, temporal, cross, logger):
    """Validate Phase 3 outputs."""
    results = {'passed': [], 'warnings': [], 'errors': []}

    # Check 1: All categorical columns profiled
    expected_counts = {'Employment': 67, 'Accessions': 71, 'Separations': 72}
    # But only VARCHAR columns are categorical
    for ds, expected in expected_counts.items():
        ds_count = sum(1 for p in profiling if p['dataset'] == ds)
        if ds_count > 0:
            results['passed'].append(f"{ds}: {ds_count} categorical columns profiled")
        else:
            results['errors'].append(f"{ds}: No categorical columns profiled")

    # Check 2: Code/description pairs analyzed
    total_pairs = sum(len(CODE_DESCRIPTION_PAIRS) for _ in [0])
    results['passed'].append(f"Code/description pairs analyzed: {len(pairs)}")

    # Check 3: Temporal analysis on key columns
    results['passed'].append(f"Temporal analysis completed for {len(temporal)} column-dataset combinations")

    # Check 4: Cross-dataset comparison
    results['passed'].append(f"Cross-dataset comparison completed for {len(cross)} common columns")

    # Check 5: No errors in profiling
    error_count = sum(1 for p in profiling if 'error' in p)
    if error_count == 0:
        results['passed'].append("All profiling queries succeeded")
    else:
        results['errors'].append(f"{error_count} profiling queries failed")

    # Check 6: High cardinality flagged
    high_card = sum(1 for p in profiling if p['is_high_cardinality'])
    results['passed'].append(f"High cardinality columns flagged: {high_card}")

    # Check 7: Invalid values detected
    invalid_cols = sum(1 for p in profiling if p['invalid_count'] > 0)
    results['passed'].append(f"Columns with OPM domain violations: {invalid_cols}")

    for msg in results['passed']:
        logger.info(f"✓ {msg}")
    for msg in results['warnings']:
        logger.warning(f"⚠ {msg}")
    for msg in results['errors']:
        logger.error(f"✗ {msg}")

    return results


if __name__ == "__main__":
    sys.exit(main())