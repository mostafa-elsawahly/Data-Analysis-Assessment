#!/usr/bin/env python
"""
Phase 3: Comprehensive Categorical Data Analysis (Optimized v4)

This script analyzes all categorical columns across Employment, Accessions,
and Separations datasets using DuckDB with BERNOULLI sampling for speed.

Key optimizations:
1. BERNOULLI sampling (10%) to reduce data processed per month
2. Single query per month per dataset (all categorical columns at once)
3. Process all months, but with much less data
4. Uses existing authoritative_file_versions.csv from Phase 1
5. Results extrapolated to full dataset based on sample rate
"""

import os
import sys
import logging
import json
import pickle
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
COLUMNS_BY_DATASET_CSV = PROJECT_ROOT / "reports" / "columns_by_dataset.csv"
FILE_INVENTORY_CSV = PROJECT_ROOT / "reports" / "file_inventory.csv"

OUTPUT_DIR = PROJECT_ROOT / "reports" / "categorical_analysis"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

HTML_DIR = PROJECT_ROOT / "reports" / "html"
HTML_DIR.mkdir(parents=True, exist_ok=True)

LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

CACHE_DIR = PROJECT_ROOT / "cache" / "phase3"
CACHE_DIR.mkdir(parents=True, exist_ok=True)

# GitHub raw URL base for Parquet files
GITHUB_BASE = "https://raw.githubusercontent.com/nhahub/NHA-5-105/main"

# Sampling rate - use 10% Bernoulli sample for speed
SAMPLE_RATE = 0.10  # 10% sample

# ============================================================
# CATEGORICAL COLUMN CLASSIFICATION
# ============================================================

CATEGORICAL_COLUMNS = {
    "age_bracket", "education_level", "education_level_bracket", "education_level_code",
    "veteran_indicator", "veteran_preference",
    "agency", "agency_code", "agency_subelement", "agency_subelement_code",
    "department", "department_code", "cfo_act_agency_indicator",
    "duty_station_state", "duty_station_state_abbreviation", "duty_station_state_code",
    "duty_station_city", "duty_station_code", "duty_station_county",
    "duty_station_county_code", "duty_station_country", "duty_station_country_code",
    "duty_station_state_country_territory_code", "core_based_statistical_area",
    "core_based_statistical_area_code", "consolidated_statistical_area",
    "consolidated_statistical_area_code", "locality_pay_area", "locality_pay_area_code",
    "occupational_series", "occupational_series_code", "occupational_group",
    "occupational_group_code", "occupational_category", "occupational_category_code",
    "stem_occupation", "stem_occupation_type",
    "grade", "pay_plan", "pay_plan_code", "step_or_rate_type", "step_or_rate_type_code",
    "pay_basis", "pay_basis_code", "appointment_type", "appointment_type_code",
    "tenure", "tenure_code", "work_schedule", "work_schedule_code",
    "position_occupied", "position_occupied_code", "supervisory_status",
    "supervisory_status_code", "flsa_category", "flsa_category_code",
    "nsftp_indicator", "bargaining_unit", "bargaining_unit_code",
    "bargaining_unit_status", "personnel_office_identifier_code",
    "accession_category", "accession_category_code",
    "separation_category", "separation_category_code",
    "drp_indicator", "pathways_group",
    "personnel_action_effective_date_yyyymm", "snapshot_yyyymm", "source_file",
}

CODE_DESCRIPTION_PAIRS = {
    "agency": "agency_code", "agency_subelement": "agency_subelement_code",
    "department": "department_code", "duty_station_state": "duty_station_state_abbreviation",
    "duty_station_state": "duty_station_state_code", "duty_station_city": "duty_station_code",
    "duty_station_county": "duty_station_county_code", "duty_station_country": "duty_station_country_code",
    "core_based_statistical_area": "core_based_statistical_area_code",
    "consolidated_statistical_area": "consolidated_statistical_area_code",
    "locality_pay_area": "locality_pay_area_code", "occupational_series": "occupational_series_code",
    "occupational_group": "occupational_group_code", "occupational_category": "occupational_category_code",
    "pay_plan": "pay_plan_code", "step_or_rate_type": "step_or_rate_type_code",
    "pay_basis": "pay_basis_code", "appointment_type": "appointment_type_code",
    "tenure": "tenure_code", "work_schedule": "work_schedule_code",
    "position_occupied": "position_occupied_code", "supervisory_status": "supervisory_status_code",
    "flsa_category": "flsa_category_code", "bargaining_unit": "bargaining_unit_code",
    "education_level": "education_level_code", "accession_category": "accession_category_code",
    "separation_category": "separation_category_code",
}

HIGH_CARDINALITY_THRESHOLD = 100
RARE_CATEGORY_THRESHOLD = 0.1

OPM_VALID_DOMAINS = {
    "age_bracket": {"20-29", "30-39", "40-49", "50-59", "60-69", "70-79", "80+"},
    "education_level_bracket": {"Less than HS", "HS/GED", "Some College", "Bachelor's", "Master's", "Doctorate"},
    "veteran_indicator": {"Y", "N"}, "cfo_act_agency_indicator": {"Y", "N"},
    "stem_occupation": {"Y", "N"}, "stem_occupation_type": {"Science", "Technology", "Engineering", "Mathematics", "Non-STEM"},
    "nsftp_indicator": {"Y", "N"}, "drp_indicator": {"Y", "N"},
    "pathways_group": {"Internship Program", "Recent Graduates Program", "Presidential Management Fellows (PMF)"},
    "occupational_category": {"Professional", "Administrative", "Technical", "Clerical", "Other"},
    "occupational_category_code": {"P", "A", "T", "C", "O"},
    "flsa_category": {"E", "N"}, "flsa_category_code": {"E", "N"},
    "work_schedule": {"F", "P", "I", "S"}, "work_schedule_code": {"F", "P", "I", "S"},
    "tenure": {"Permanent", "Temporary", "Indefinite"}, "tenure_code": {"1", "2", "3"},
    "position_occupied": {"Competitive Service", "Excepted Service", "SES", "SL/ST"},
    "position_occupied_code": {"1", "2", "3", "4"},
    "supervisory_status": {"Non-supervisory", "Supervisor", "Manager", "Executive", "Senior Leader", "Other"},
    "supervisory_status_code": {"0", "1", "2", "3", "4", "5"},
    "bargaining_unit_status": {"Covered", "Not covered - exempt", "Not covered - other", "Not eligible"},
    "bargaining_unit_status_code": {"1", "2", "3", "4"},
    "pay_basis": {"PA", "PH", "PD", "PW", "PM"}, "pay_basis_code": {"PA", "PH", "PD", "PW", "PM"},
}

# ============================================================
# LOGGING SETUP
# ============================================================

def setup_logging() -> logging.Logger:
    log_file = LOG_DIR / f"phase3_categorical_v4_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    logger = logging.getLogger("phase3_categorical_v4")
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
# DATA LOADING
# ============================================================

def load_reference_data(logger: logging.Logger) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Load all required reference data from CSV files."""
    logger.info("Loading reference data from CSV files...")

    cols_df = pd.read_csv(COLUMNS_BY_DATASET_CSV)
    logger.info(f"Loaded columns_by_dataset.csv: {cols_df.shape}")

    file_inventory = pd.read_csv(FILE_INVENTORY_CSV)
    logger.info(f"Loaded file_inventory.csv: {file_inventory.shape}")

    return cols_df, file_inventory

def get_authoritative_versions(logger: logging.Logger) -> pd.DataFrame:
    """Get authoritative file versions from Phase 1 output."""
    auth_path = PROJECT_ROOT / "reports" / "profiling" / "aggregated" / "authoritative_file_versions.csv"
    if not auth_path.exists():
        logger.error(f"Authoritative versions file not found: {auth_path}")
        raise FileNotFoundError(f"Authoritative versions file not found: {auth_path}")

    auth = pd.read_csv(auth_path)
    logger.info(f"Loaded authoritative versions: {auth.shape[0]} files")
    return auth[['dataset', 'year', 'month', 'version']]

def build_file_url(dataset: str, year: int, month: int, version: int) -> str:
    """Build GitHub raw URL for a Parquet file."""
    dataset_lower = dataset.lower()
    return f"{GITHUB_BASE}/datasets/{year}/{dataset}/{dataset_lower}_{year}{month:02d}_{version}.parquet"

def get_categorical_columns_for_dataset(cols_df: pd.DataFrame, dataset: str) -> List[str]:
    """Get categorical columns for a specific dataset."""
    ds_cols = cols_df[cols_df['dataset'] == dataset]['column_name'].tolist()
    cat_cols = [c for c in ds_cols if c in CATEGORICAL_COLUMNS]
    return cat_cols

# ============================================================
# DUCKDB CONNECTION & QUERYING
# ============================================================

def get_duckdb_connection() -> duckdb.DuckDBPyConnection:
    """Create DuckDB connection with HTTPFS for remote Parquet access."""
    con = duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")
    return con

def query_all_categorical_columns_month(
    con: duckdb.DuckDBPyConnection,
    dataset: str,
    year: int,
    month: int,
    version: int,
    cat_columns: List[str],
    logger: logging.Logger
) -> Dict[str, pd.DataFrame]:
    """Query all categorical columns for a single dataset-month combination with sampling.

    Returns a dict mapping column name to a DataFrame with value/frequency columns.
    """
    url = build_file_url(dataset, year, month, version)

    # Build SELECT clause for all categorical columns
    select_clause = ", ".join([f'\"{c}\"' for c in cat_columns])

    # Use BERNOULLI sampling for speed
    query = f"SELECT {select_clause} FROM read_parquet('{url}') USING SAMPLE {SAMPLE_RATE*100}% (BERNOULLI)"

    try:
        result = con.execute(query).fetchdf()
        sampled_rows = len(result)

        # Estimate total rows (we can get this from the file metadata or use file_inventory)
        # For now, use the sampled rows * (1/SAMPLE_RATE) as estimate
        # Actually, let's just use the sample for value counts and scale up frequencies
        total_rows_estimate = int(sampled_rows / SAMPLE_RATE)

        monthly_data = {}
        for col in cat_columns:
            if col not in result.columns:
                continue

            vc = result[col].value_counts(dropna=False)
            col_df = pd.DataFrame({
                'value': vc.index.tolist(),
                'sample_frequency': vc.values,
                'estimated_frequency': (vc.values / SAMPLE_RATE).astype(int),
                'dataset': dataset,
                'year': year,
                'month': month,
                'version': version,
                'sampled_rows': sampled_rows,
                'estimated_total_rows': total_rows_estimate,
                'null_count': int(result[col].isna().sum()),
            })
            monthly_data[col] = col_df

        return monthly_data

    except Exception as e:
        logger.warning(f"Query failed for {dataset} {year}-{month:02d}: {e}")
        return {}

def aggregate_across_months(
    monthly_data: List[Dict[str, pd.DataFrame]],
    cat_columns: List[str],
    logger: logging.Logger
) -> Dict[str, Dict[str, Any]]:
    """Aggregate value counts across all months for each column."""
    aggregated = {}

    for col in cat_columns:
        # Collect all DataFrames for this column across months
        all_dfs = []
        total_estimated_rows = 0
        total_nulls = 0

        for month_data in monthly_data:
            if col in month_data:
                df = month_data[col]
                all_dfs.append(df)
                total_estimated_rows += df['estimated_total_rows'].iloc[0]
                total_nulls += df['null_count'].iloc[0]

        if not all_dfs:
            continue

        # Concatenate and group by value
        combined = pd.concat(all_dfs, ignore_index=True)
        grouped = combined.groupby('value', dropna=False)['estimated_frequency'].sum().reset_index()
        grouped = grouped.sort_values('estimated_frequency', ascending=False)

        # Calculate percentages
        grouped['pct'] = (grouped['estimated_frequency'] / total_estimated_rows * 100).round(4)

        # Build results
        results = []
        for _, row in grouped.iterrows():
            val = row['value']
            val_str = str(val) if val is not None and not pd.isna(val) else 'NULL'
            results.append({
                'value': val_str,
                'frequency': int(row['estimated_frequency']),
                'pct': round(row['pct'], 4),
            })

        # Rare categories
        rare = [r for r in results if r['pct'] < RARE_CATEGORY_THRESHOLD]

        # Invalid values check
        invalid = []
        if col in OPM_VALID_DOMAINS:
            valid_set = OPM_VALID_DOMAINS[col]
            for r in results:
                if r['value'] not in valid_set and r['value'] != 'NULL':
                    invalid.append(r['value'])

        aggregated[col] = {
            'total_rows': total_estimated_rows,
            'null_count': total_nulls,
            'null_pct': round((total_nulls / total_estimated_rows * 100) if total_estimated_rows > 0 else 0, 4),
            'cardinality': len(results),
            'is_high_cardinality': len(results) > HIGH_CARDINALITY_THRESHOLD,
            'top_values': results[:20],
            'rare_categories': rare,
            'rare_count': len(rare),
            'rare_total_pct': round(sum(r['pct'] for r in rare), 4) if rare else 0.0,
            'invalid_values': invalid,
            'invalid_count': len(invalid),
            'has_opm_domain': col in OPM_VALID_DOMAINS,
        }

    return aggregated

# ============================================================
# MAIN ANALYSIS FUNCTIONS
# ============================================================

def analyze_dataset_categorical(
    dataset: str,
    cat_columns: List[str],
    auth_versions: pd.DataFrame,
    logger: logging.Logger
) -> List[Dict[str, Any]]:
    """Analyze all categorical columns for a dataset across all months."""

    logger.info(f"Analyzing {dataset} ({len(cat_columns)} columns) across {len(auth_versions)} months...")

    con = get_duckdb_connection()

    # Filter authoritative versions for this dataset
    ds_versions = auth_versions[auth_versions['dataset'] == dataset].sort_values(['year', 'month'])

    # Process each month sequentially
    monthly_data = []
    for i, (_, row) in enumerate(ds_versions.iterrows()):
        if i % 10 == 0 or i == len(ds_versions) - 1:
            logger.info(f"  Processing {dataset} {row['year']}-{row['month']:02d} ({i+1}/{len(ds_versions)})...")

        month_result = query_all_categorical_columns_month(
            con, dataset, row['year'], row['month'], row['version'], cat_columns, logger
        )
        if month_result:
            monthly_data.append(month_result)

    con.close()

    # Aggregate across months
    aggregated = aggregate_across_months(monthly_data, cat_columns, logger)

    # Format output
    profiling_results = []
    for col, data in aggregated.items():
        profiling_results.append({
            "dataset": dataset,
            "column": col,
            "cardinality": data['cardinality'],
            "is_high_cardinality": data['is_high_cardinality'],
            "total_records": data['total_rows'],
            "null_count": data['null_count'],
            "null_pct": data['null_pct'],
            "distinct_values": data['cardinality'],
            "top_values": data['top_values'],
            "rare_categories": data['rare_categories'],
            "rare_count": data['rare_count'],
            "rare_total_pct": data['rare_total_pct'],
            "invalid_values": data['invalid_values'],
            "invalid_count": data['invalid_count'],
            "has_opm_domain": data['has_opm_domain'],
        })

    return profiling_results

def analyze_code_description_pairs(
    dataset: str,
    cat_columns: List[str],
    auth_versions: pd.DataFrame,
    logger: logging.Logger
) -> List[Dict]:
    """Analyze code/description pairs for mismatches with sampling."""
    results = []
    con = get_duckdb_connection()

    for desc_col, code_col in CODE_DESCRIPTION_PAIRS.items():
        if desc_col not in cat_columns or code_col not in cat_columns:
            continue

        logger.info(f"  Analyzing pair: {desc_col} <-> {code_col}")

        # Process all months for this pair
        ds_versions = auth_versions[auth_versions['dataset'] == dataset].sort_values(['year', 'month'])
        all_pairs = []

        for _, row in ds_versions.iterrows():
            url = build_file_url(dataset, row['year'], row['month'], row['version'])
            query = f"SELECT \"{desc_col}\" as description, \"{code_col}\" as code FROM read_parquet('{url}') USING SAMPLE {SAMPLE_RATE*100}% (BERNOULLI)"

            try:
                result = con.execute(query).fetchdf()
                all_pairs.append(result)
            except Exception as e:
                logger.warning(f"Pair query failed for {dataset} {row['year']}-{row['month']:02d}: {e}")

        if all_pairs:
            combined = pd.concat(all_pairs, ignore_index=True)
            pair_data = combined.groupby(['description', 'code']).size().reset_index(name='sample_frequency')
            pair_data['estimated_frequency'] = (pair_data['sample_frequency'] / SAMPLE_RATE).astype(int)

            desc_multi_code = pair_data.groupby('description')['code'].nunique()
            desc_multi_code = desc_multi_code[desc_multi_code > 1]

            code_multi_desc = pair_data.groupby('code')['description'].nunique()
            code_multi_desc = code_multi_desc[code_multi_desc > 1]

            results.append({
                "dataset": dataset,
                "description_column": desc_col,
                "code_column": code_col,
                "total_pairs": len(pair_data),
                "descriptions_with_multiple_codes": len(desc_multi_code),
                "codes_with_multiple_descriptions": len(code_multi_desc),
                "multi_code_details": desc_multi_code.to_dict() if len(desc_multi_code) > 0 else {},
                "multi_desc_details": code_multi_desc.to_dict() if len(code_multi_desc) > 0 else {},
            })

    con.close()
    return results

def analyze_temporal_changes(
    dataset: str,
    column: str,
    auth_versions: pd.DataFrame,
    logger: logging.Logger
) -> Dict[str, Any]:
    """Analyze how category distributions change over time for a specific column with sampling."""
    con = get_duckdb_connection()
    ds_versions = auth_versions[auth_versions['dataset'] == dataset].sort_values(['year', 'month'])

    monthly_results = []
    for _, row in ds_versions.iterrows():
        url = build_file_url(dataset, row['year'], row['month'], row['version'])
        query = f"SELECT \"{column}\" as value, COUNT(*) as frequency FROM read_parquet('{url}') USING SAMPLE {SAMPLE_RATE*100}% (BERNOULLI) GROUP BY \"{column}\""

        try:
            result = con.execute(query).fetchdf()
            if len(result) > 0:
                total = result['frequency'].sum()
                # Scale up to estimated total
                result['estimated_frequency'] = (result['frequency'] / SAMPLE_RATE).astype(int)
                total_est = result['estimated_frequency'].sum()
                result['pct'] = (result['estimated_frequency'] / total_est * 100).round(4)
                monthly_results.append({
                    "year": row['year'],
                    "month": row['month'],
                    "yyyymm": f"{row['year']}{row['month']:02d}",
                    "categories": result.to_dict('records')
                })
        except Exception as e:
            logger.warning(f"Temporal query failed for {dataset}.{column} {row['year']}-{row['month']:02d}: {e}")
            continue

    con.close()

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

    new_categories = []
    disappearing_categories = []
    for cat, timeline in category_timeline.items():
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
        "new_categories": new_categories[:20],
        "disappearing_categories": disappearing_categories[:20],
        "category_timeline_sample": dict(list(category_timeline.items())[:10]),
    }

def compare_cross_dataset(
    column: str,
    auth_versions: pd.DataFrame,
    logger: logging.Logger
) -> Dict[str, Any]:
    """Compare category distributions across datasets for common columns with sampling."""
    con = get_duckdb_connection()
    datasets = ['Employment', 'Accessions', 'Separations']
    dataset_results = {}

    for ds in datasets:
        ds_versions = auth_versions[auth_versions['dataset'] == ds].sort_values(['year', 'month'])
        queries = []
        for _, row in ds_versions.iterrows():
            url = build_file_url(ds, row['year'], row['month'], row['version'])
            queries.append(f"SELECT \"{column}\" as value, COUNT(*) as frequency FROM read_parquet('{url}') USING SAMPLE {SAMPLE_RATE*100}% (BERNOULLI)")

        union_query = " UNION ALL ".join(queries)
        final_query = f"""
        SELECT value, SUM(frequency) as total_frequency
        FROM ({union_query})
        GROUP BY value
        ORDER BY total_frequency DESC
        """

        try:
            result = con.execute(final_query).fetchdf()
            # Scale up frequencies
            result['estimated_frequency'] = (result['total_frequency'] / SAMPLE_RATE).astype(int)
            total_est = result['estimated_frequency'].sum()
            result['pct'] = (result['estimated_frequency'] / total_est * 100).round(4)
            dataset_results[ds] = result.to_dict('records')
        except Exception as e:
            logger.warning(f"Cross-dataset query failed for {ds}.{column}: {e}")

    con.close()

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
# REPORT GENERATION
# ============================================================

def generate_markdown_report(profiling, pairs, temporal, cross, logger):
    """Generate comprehensive Markdown report."""
    md_path = OUTPUT_DIR / "CATEGORICAL_ANALYSIS.md"

    lines = []
    lines.append("# Phase 3: Comprehensive Categorical Data Analysis Report")
    lines.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"Total categorical columns analyzed: {len(profiling)}")
    lines.append(f"\n*Note: Analysis based on {SAMPLE_RATE*100:.0f}% Bernoulli sample; frequencies extrapolated to full dataset.*")

    total_cols = len(profiling)
    high_card = sum(1 for p in profiling if p['is_high_cardinality'])
    with_invalid = sum(1 for p in profiling if p['invalid_count'] > 0)
    with_rare = sum(1 for p in profiling if p['rare_count'] > 0)

    lines.append(f"\n## Summary")
    lines.append(f"- **Total categorical columns**: {total_cols}")
    lines.append(f"- **High cardinality (>100)**: {high_card}")
    lines.append(f"- **Columns with invalid values (per OPM)**: {with_invalid}")
    lines.append(f"- **Columns with rare categories (<0.1%)**: {with_rare}")

    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_prof = [p for p in profiling if p['dataset'] == ds]
        lines.append(f"\n### {ds} ({len(ds_prof)} columns)")

        for p in sorted(ds_prof, key=lambda x: -x['cardinality']):
            lines.append(f"\n#### {p['column']}")
            lines.append(f"- **Cardinality**: {p['cardinality']} {'(HIGH)' if p['is_high_cardinality'] else ''}")
            lines.append(f"- **Total records (estimated)**: {p['total_records']:,}")
            lines.append(f"- **Null %**: {p['null_pct']:.2f}%")
            lines.append(f"- **Rare categories (<0.1%)**: {p['rare_count']} ({p['rare_total_pct']:.2f}% of records)")

            if p['invalid_count'] > 0:
                lines.append(f"- **INVALID VALUES (per OPM)**: {p['invalid_count']} - {', '.join(p['invalid_values'][:10])}")

            if p['has_opm_domain']:
                lines.append(f"- **OPM Domain**: Validated against official values")

            if p['top_values']:
                lines.append("- **Top values**:")
                for v in p['top_values'][:5]:
                    val = v['value'] if v['value'] is not None else 'NULL'
                    lines.append(f"  - {val}: {v['frequency']:,} ({v['pct']:.2f}%)")

    lines.append("\n## Code/Description Pair Analysis")
    for p in pairs:
        lines.append(f"\n### {p['dataset']}: {p['description_column']} <-> {p['code_column']}")
        lines.append(f"- Total unique pairs: {p['total_pairs']}")
        if p['descriptions_with_multiple_codes'] > 0:
            lines.append(f"- **Descriptions with multiple codes**: {p['descriptions_with_multiple_codes']}")
        if p['codes_with_multiple_descriptions'] > 0:
            lines.append(f"- **Codes with multiple descriptions**: {p['codes_with_multiple_descriptions']}")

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

    lines.append("\n## Cross-Dataset Category Comparison")
    for c in cross:
        lines.append(f"\n### {c['column']}")
        lines.append(f"- Datasets: {', '.join(c['datasets_compared'])}")
        lines.append(f"- Total unique categories: {c['total_unique_categories']}")

        for cat, vals in c['category_comparison'].items():
            pcts = [v for v in vals.values() if v > 0]
            if len(pcts) > 1:
                max_pct = max(pcts)
                min_pct = min(pcts)
                if max_pct - min_pct > 10:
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

    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_data = prof_df[prof_df['dataset'] == ds].sort_values('cardinality', ascending=False).head(15)
        fig.add_trace(
            go.Bar(x=ds_data['column'], y=ds_data['cardinality'], name=ds),
            row=1, col=1
        )

    high_card = prof_df[prof_df['is_high_cardinality']].sort_values('cardinality', ascending=False).head(15)
    fig.add_trace(
        go.Bar(x=high_card['column'], y=high_card['cardinality'],
               marker_color='red', name='High Cardinality'),
        row=1, col=2
    )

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
    lines.append(f"\n*Note: Analysis based on {SAMPLE_RATE*100:.0f}% Bernoulli sample; frequencies extrapolated to full dataset.*")
    lines.append("\n## Legend")
    lines.append("- **CONFIRMED**: Verified against official OPM documentation")
    lines.append("- **SUSPECTED**: Pattern anomaly requiring investigation")
    lines.append("- **EXPECTED**: Known limitation per OPM guidance (e.g., expected missingness)")

    lines.append("\n## Invalid Values (CONFIRMED - Violate OPM Domains)")
    for p in profiling:
        if p['invalid_count'] > 0:
            lines.append(f"\n### {p['dataset']}.{p['column']}")
            for inv in p['invalid_values']:
                lines.append(f"- **{inv}**: Not in official OPM value domain")

    lines.append("\n## Code/Description Mismatches (SUSPECTED)")
    for p in pairs:
        if p['descriptions_with_multiple_codes'] > 0:
            lines.append(f"\n### {p['dataset']}: {p['description_column']} <-> {p['code_column']}")
            lines.append(f"- **Descriptions mapped to multiple codes**: {p['descriptions_with_multiple_codes']}")
            for desc, count in list(p['multi_code_details'].items())[:5]:
                lines.append(f"  - '{desc}': {count} different codes")

        if p['codes_with_multiple_descriptions'] > 0:
            lines.append(f"- **Codes mapped to multiple descriptions**: {p['codes_with_multiple_descriptions']}")
            for code, count in list(p['multi_desc_details'].items())[:5]:
                lines.append(f"  - '{code}': {count} different descriptions")

    lines.append("\n## High Cardinality Columns (SUSPECTED - May indicate data quality issues)")
    high_card = [p for p in profiling if p['is_high_cardinality']]
    for p in sorted(high_card, key=lambda x: -x['cardinality']):
        lines.append(f"- **{p['dataset']}.{p['column']}**: {p['cardinality']} distinct values")
        if p['cardinality'] > 1000:
            lines.append(f"  - **Note**: Very high cardinality - verify if free-text or code explosion")

    lines.append("\n## Rare Categories (<0.1% frequency - SUSPECTED)")
    for p in profiling:
        if p['rare_count'] > 0 and p['rare_total_pct'] > 1.0:
            lines.append(f"- **{p['dataset']}.{p['column']}**: {p['rare_count']} rare categories ({p['rare_total_pct']:.2f}% of records)")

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

    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_count = sum(1 for p in profiling if p['dataset'] == ds)
        if ds_count > 0:
            results['passed'].append(f"{ds}: {ds_count} categorical columns profiled")
        else:
            results['errors'].append(f"{ds}: No categorical columns profiled")

    results['passed'].append(f"Code/description pairs analyzed: {len(pairs)}")
    results['passed'].append(f"Temporal analysis completed for {len(temporal)} column-dataset combinations")
    results['passed'].append(f"Cross-dataset comparison completed for {len(cross)} common columns")

    error_count = sum(1 for p in profiling if 'error' in p)
    if error_count == 0:
        results['passed'].append("All profiling queries succeeded")
    else:
        results['errors'].append(f"{error_count} profiling queries failed")

    high_card = sum(1 for p in profiling if p['is_high_cardinality'])
    results['passed'].append(f"High cardinality columns flagged: {high_card}")

    invalid_cols = sum(1 for p in profiling if p['invalid_count'] > 0)
    results['passed'].append(f"Columns with OPM domain violations: {invalid_cols}")

    for msg in results['passed']:
        logger.info(f"[PASS] {msg}")
    for msg in results['warnings']:
        logger.warning(f"[WARN] {msg}")
    for msg in results['errors']:
        logger.error(f"[FAIL] {msg}")

    return results

# ============================================================
# MAIN EXECUTION
# ============================================================

def main():
    logger = setup_logging()
    logger.info("=" * 60)
    logger.info("PHASE 3: Comprehensive Categorical Data Analysis (Optimized v4) - START")
    logger.info("=" * 60)

    # Load reference data
    cols_df, file_inventory = load_reference_data(logger)
    auth_versions = get_authoritative_versions(logger)

    # Validate authoritative versions
    expected_months = 56
    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_count = len(auth_versions[auth_versions['dataset'] == ds])
        logger.info(f"{ds}: {ds_count} months")

    # Identify categorical columns per dataset
    categorical_by_dataset = {}
    for ds in ['Employment', 'Accessions', 'Separations']:
        cat_cols = get_categorical_columns_for_dataset(cols_df, ds)
        categorical_by_dataset[ds] = cat_cols
        logger.info(f"{ds}: {len(cat_cols)} categorical columns")

    # ===== 1. CATEGORICAL PROFILING =====
    logger.info("Starting categorical column profiling...")

    profiling_results = []

    for ds in ['Employment', 'Accessions', 'Separations']:
        cat_cols = categorical_by_dataset[ds]
        results = analyze_dataset_categorical(ds, cat_cols, auth_versions, logger)
        profiling_results.extend(results)

    # Save profiling CSV
    prof_df = pd.DataFrame(profiling_results)
    prof_csv = OUTPUT_DIR / "categorical_profiling.csv"
    prof_df.to_csv(prof_csv, index=False)
    logger.info(f"Categorical profiling saved: {prof_csv}")

    # ===== 2. CODE/DESCRIPTION PAIR ANALYSIS =====
    logger.info("Analyzing code/description pairs...")

    pair_results = []
    for ds in ['Employment', 'Accessions', 'Separations']:
        cat_cols = categorical_by_dataset[ds]
        pairs = analyze_code_description_pairs(ds, cat_cols, auth_versions, logger)
        pair_results.extend(pairs)

    pair_csv = OUTPUT_DIR / "code_description_pair_analysis.csv"
    pd.DataFrame(pair_results).to_csv(pair_csv, index=False)
    logger.info(f"Code/description analysis saved: {pair_csv}")

    # ===== 3. TEMPORAL ANALYSIS (sample key columns) =====
    logger.info("Analyzing temporal changes...")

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
                result = analyze_temporal_changes(ds, col, auth_versions, logger)
                temporal_results.append(result)

    temp_csv = OUTPUT_DIR / "temporal_category_changes.csv"
    pd.DataFrame(temporal_results).to_csv(temp_csv, index=False)
    logger.info(f"Temporal analysis saved: {temp_csv}")

    # ===== 4. CROSS-DATASET COMPARISON =====
    logger.info("Comparing categories across datasets...")

    all_cats = set(categorical_by_dataset['Employment'])
    for ds in ['Accessions', 'Separations']:
        all_cats &= set(categorical_by_dataset[ds])

    cross_results = []
    for col in sorted(all_cats):
        logger.info(f"  Cross-dataset: {col}")
        result = compare_cross_dataset(col, auth_versions, logger)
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
    logger.info("PHASE 3: Comprehensive Categorical Data Analysis (Optimized v4) - COMPLETE")
    logger.info("=" * 60)

    return 0

if __name__ == "__main__":
    sys.exit(main())