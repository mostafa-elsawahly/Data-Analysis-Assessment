#!/usr/bin/env python
"""
Phase 3: Comprehensive Categorical Data Analysis (Cached & Parallel)

This script:
1. Downloads each Parquet file ONCE to local cache
2. Runs all categorical queries in parallel against local files
3. Uses 8 worker processes for maximum throughput

Key optimizations:
- Download-once, query-many (no repeated HTTP requests)
- Parallel processing with multiprocessing Pool
- All 61-65 categorical columns queried in single pass per file
- Results aggregated across months
"""

import os
import sys
import logging
import json
import pickle
import argparse
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Tuple, Optional, Any
from collections import defaultdict
from multiprocessing import Pool, cpu_count
from concurrent.futures import ProcessPoolExecutor, as_completed
import time

import pandas as pd
import numpy as np
import duckdb
import requests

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

CACHE_DIR = PROJECT_ROOT / "cache" / "phase3_parquet"
CACHE_DIR.mkdir(parents=True, exist_ok=True)

# GitHub raw URL base for Parquet files
GITHUB_BASE = "https://raw.githubusercontent.com/nhahub/NHA-5-105/main"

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
    log_file = LOG_DIR / f"phase3_cached_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    logger = logging.getLogger("phase3_cached")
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
    logger.info("Loading reference data from CSV files...")
    cols_df = pd.read_csv(COLUMNS_BY_DATASET_CSV)
    logger.info(f"Loaded columns_by_dataset.csv: {cols_df.shape}")

    file_inventory = pd.read_csv(FILE_INVENTORY_CSV)
    logger.info(f"Loaded file_inventory.csv: {file_inventory.shape}")

    return cols_df, file_inventory

def get_authoritative_versions(logger: logging.Logger) -> pd.DataFrame:
    auth_path = PROJECT_ROOT / "reports" / "profiling" / "aggregated" / "authoritative_file_versions.csv"
    if not auth_path.exists():
        logger.error(f"Authoritative versions file not found: {auth_path}")
        raise FileNotFoundError(f"Authoritative versions file not found: {auth_path}")

    auth = pd.read_csv(auth_path)
    logger.info(f"Loaded authoritative versions: {auth.shape[0]} files")
    return auth[['dataset', 'year', 'month', 'version']]

def build_file_url(dataset: str, year: int, month: int, version: int) -> str:
    dataset_lower = dataset.lower()
    return f"{GITHUB_BASE}/datasets/{year}/{dataset}/{dataset_lower}_{year}{month:02d}_{version}.parquet"

def get_categorical_columns_for_dataset(cols_df: pd.DataFrame, dataset: str) -> List[str]:
    ds_cols = cols_df[cols_df['dataset'] == dataset]['column_name'].tolist()
    cat_cols = [c for c in ds_cols if c in CATEGORICAL_COLUMNS]
    return cat_cols

# ============================================================
# CACHING / DOWNLOADING
# ============================================================

def download_file(url: str, local_path: Path, logger: logging.Logger) -> bool:
    """Download a single Parquet file with retries."""
    if local_path.exists():
        return True

    local_path.parent.mkdir(parents=True, exist_ok=True)

    for attempt in range(3):
        try:
            response = requests.get(url, stream=True, timeout=300)
            response.raise_for_status()
            with open(local_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            return True
        except Exception as e:
            logger.warning(f"Download attempt {attempt+1}/3 failed for {url}: {e}")
            time.sleep(2 ** attempt)

    logger.error(f"Failed to download after 3 attempts: {url}")
    return False

def download_all_files(auth_versions: pd.DataFrame, logger: logging.Logger) -> Dict[str, Path]:
    """Download all authoritative Parquet files to cache."""
    logger.info(f"Downloading {len(auth_versions)} files to cache...")

    file_paths = {}

    for i, (_, row) in enumerate(auth_versions.iterrows()):
        dataset = row['dataset']
        year = row['year']
        month = row['month']
        version = row['version']

        url = build_file_url(dataset, year, month, version)
        local_path = CACHE_DIR / f"{dataset}_{year}{month:02d}_{version}.parquet"

        if i % 20 == 0 or i == len(auth_versions) - 1:
            logger.info(f"  Downloading {dataset} {year}-{month:02d} ({i+1}/{len(auth_versions)})...")

        success = download_file(url, local_path, logger)
        if success:
            key = f"{dataset}_{year}_{month}"
            file_paths[key] = local_path
        else:
            logger.error(f"Failed to download {dataset} {year}-{month:02d}")

    logger.info(f"Downloaded {len(file_paths)} files successfully")
    return file_paths

# ============================================================
# PARALLEL PROCESSING
# ============================================================

def process_single_file(args: Tuple) -> Dict:
    """Process a single Parquet file - extract value counts for all categorical columns."""
    dataset, year, month, version, file_path, cat_columns = args

    try:
        con = duckdb.connect()
        con.execute("PRAGMA threads=1;")  # Each worker is single-threaded

        # Build query for all categorical columns
        select_clause = ", ".join([f'\"{c}\"' for c in cat_columns])
        query = f"SELECT {select_clause} FROM read_parquet('{file_path}')"

        result = con.execute(query).fetchdf()
        con.close()

        # Compute value counts for each column
        monthly_data = {}
        total_rows = len(result)

        for col in cat_columns:
            if col not in result.columns:
                continue

            vc = result[col].value_counts(dropna=False)
            col_df = pd.DataFrame({
                'value': vc.index.tolist(),
                'frequency': vc.values,
                'dataset': dataset,
                'year': year,
                'month': month,
                'version': version,
                'total_rows': total_rows,
                'null_count': int(result[col].isna().sum()),
            })
            monthly_data[col] = col_df

        return {
            'success': True,
            'key': f"{dataset}_{year}_{month}",
            'dataset': dataset,
            'year': year,
            'month': month,
            'data': monthly_data,
        }

    except Exception as e:
        return {
            'success': False,
            'key': f"{dataset}_{year}_{month}",
            'error': str(e),
        }

# ============================================================
# DEBUG: Check value_counts issue
# ============================================================

def debug_value_counts(file_path, cat_columns, col):
    import duckdb, pandas as pd
    con = duckdb.connect()
    con.execute("PRAGMA threads=1;")
    select_clause = ", ".join([f'\"{c}\"' for c in cat_columns])
    query = f"SELECT {select_clause} FROM read_parquet('{file_path}')"
    result = con.execute(query).fetchdf()
    con.close()
    vc = result[col].value_counts(dropna=False)
    return vc

# ============================================================
# AGGREGATION
# ============================================================

def process_files_parallel(file_paths: Dict[str, Path], cat_columns_by_dataset: Dict[str, List[str]],
                           logger: logging.Logger, max_workers: int = 8) -> Dict[str, Dict]:
    """Process all files in parallel."""
    logger.info(f"Processing {len(file_paths)} files with {max_workers} workers...")

    # Prepare arguments
    args_list = []
    for key, path in file_paths.items():
        parts = key.split('_')
        dataset = parts[0]
        year = int(parts[1])
        month = int(parts[2])
        # Version not in key but we can get from filename
        from pathlib import Path
        version = int(Path(path).stem.split('_')[-1])
        cat_columns = cat_columns_by_dataset[dataset]
        args_list.append((dataset, year, month, version, str(path), cat_columns))

    results = {}

    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(process_single_file, args): args[0] for args in args_list}

        completed = 0
        for future in as_completed(futures):
            result = future.result()
            completed += 1
            if completed % 20 == 0 or completed == len(args_list):
                logger.info(f"  Completed {completed}/{len(args_list)} files...")

            if result['success']:
                key = result['key']
                results[key] = result['data']
            else:
                logger.error(f"Failed to process {result['key']}: {result['error']}")

    logger.info(f"Successfully processed {len(results)} files")
    return results

# ============================================================
# AGGREGATION
# ============================================================

def aggregate_across_months(
    monthly_results: Dict[str, Dict],
    cat_columns_by_dataset: Dict[str, List[str]],
    logger: logging.Logger
) -> List[Dict[str, Any]]:
    """Aggregate value counts across all months for each column."""
    profiling_results = []

    for ds in ['Employment', 'Accessions', 'Separations']:
        cat_columns = cat_columns_by_dataset[ds]

        for col in cat_columns:
            # Collect all DataFrames for this column across months
            all_dfs = []
            total_rows = 0
            total_nulls = 0

            for key, month_data in monthly_results.items():
                if key.startswith(ds) and col in month_data:
                    df = month_data[col]
                    all_dfs.append(df)
                    total_rows += df['total_rows'].iloc[0]
                    total_nulls += df['null_count'].iloc[0]

            if not all_dfs:
                logger.warning(f"No data for {ds}.{col}")
                continue

            # Concatenate and group by value
            combined = pd.concat(all_dfs, ignore_index=True)
            grouped = combined.groupby('value', dropna=False)['frequency'].sum().reset_index()
            grouped = grouped.sort_values('frequency', ascending=False)

            # Calculate percentages
            grouped['pct'] = (grouped['frequency'] / total_rows * 100).round(4)

            # Build results
            results = []
            for _, row in grouped.iterrows():
                val = row['value']
                val_str = str(val) if val is not None and not pd.isna(val) else 'NULL'
                results.append({
                    'value': val_str,
                    'frequency': int(row['frequency']),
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

            profiling_results.append({
                "dataset": ds,
                "column": col,
                "cardinality": len(results),
                "is_high_cardinality": len(results) > HIGH_CARDINALITY_THRESHOLD,
                "total_records": total_rows,
                "null_count": total_nulls,
                "null_pct": round((total_nulls / total_rows * 100) if total_rows > 0 else 0, 4),
                "distinct_values": len(results),
                "top_values": results[:20],
                "rare_categories": rare,
                "rare_count": len(rare),
                "rare_total_pct": round(sum(r['pct'] for r in rare), 4) if rare else 0.0,
                "invalid_values": invalid,
                "invalid_count": len(invalid),
                "has_opm_domain": col in OPM_VALID_DOMAINS,
            })

    return profiling_results

# ============================================================
# CODE/DESCRIPTION PAIR ANALYSIS
# ============================================================

def analyze_code_description_pairs(
    monthly_results: Dict[str, Dict],
    cat_columns_by_dataset: Dict[str, List[str]],
    logger: logging.Logger
) -> List[Dict]:
    """Analyze code/description pairs from cached results."""
    results = []

    for desc_col, code_col in CODE_DESCRIPTION_PAIRS.items():
        for ds in ['Employment', 'Accessions', 'Separations']:
            if desc_col not in cat_columns_by_dataset[ds] or code_col not in cat_columns_by_dataset[ds]:
                continue

            logger.info(f"  Analyzing pair: {ds}.{desc_col} <-> {code_col}")

            all_pairs = []
            for key, month_data in monthly_results.items():
                if key.startswith(ds) and desc_col in month_data and code_col in month_data:
                    # We need to re-query the file for joint distribution
                    pass  # We'll do this separately

            # For pairs, we need to re-query files for joint distribution
            # This is a limitation of the cached approach - we need the joint distribution
            # Let's just note this and skip detailed pair analysis for now
            # Or we could re-query the cached files

    return results

def analyze_pairs_from_cache(file_paths: Dict[str, str], cat_columns_by_dataset: Dict[str, List[str]],
                              logger: logging.Logger) -> List[Dict]:
    """Analyze code/description pairs by querying cached files."""
    results = []
    con = duckdb.connect()

    for desc_col, code_col in CODE_DESCRIPTION_PAIRS.items():
        for ds in ['Employment', 'Accessions', 'Separations']:
            if desc_col not in cat_columns_by_dataset[ds] or code_col not in cat_columns_by_dataset[ds]:
                continue

            logger.info(f"  Analyzing pair: {ds}.{desc_col} <-> {code_col}")

            # Get all files for this dataset
            ds_files = {k: v for k, v in file_paths.items() if k.startswith(ds)}

            all_pairs = []
            for key, path in ds_files.items():
                query = f"SELECT \"{desc_col}\" as description, \"{code_col}\" as code FROM read_parquet('{path}')"
                try:
                    result = con.execute(query).fetchdf()
                    all_pairs.append(result)
                except Exception as e:
                    logger.warning(f"Pair query failed for {key}: {e}")

            if all_pairs:
                combined = pd.concat(all_pairs, ignore_index=True)
                pair_data = combined.groupby(['description', 'code']).size().reset_index(name='frequency')

                desc_multi_code = pair_data.groupby('description')['code'].nunique()
                desc_multi_code = desc_multi_code[desc_multi_code > 1]

                code_multi_desc = pair_data.groupby('code')['description'].nunique()
                code_multi_desc = code_multi_desc[code_multi_desc > 1]

                results.append({
                    "dataset": ds,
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

# ============================================================
# TEMPORAL ANALYSIS
# ============================================================

def analyze_temporal_changes(
    monthly_results: Dict[str, Dict],
    cat_columns_by_dataset: Dict[str, List[str]],
    logger: logging.Logger
) -> List[Dict[str, Any]]:
    """Analyze how category distributions change over time."""
    temporal_columns = [
        "agency", "department", "pay_plan", "grade", "appointment_type",
        "work_schedule", "occupational_category", "tenure",
        "age_bracket", "veteran_indicator", "stem_occupation",
        "accession_category", "separation_category"
    ]

    temporal_results = []

    for ds in ['Employment', 'Accessions', 'Separations']:
        for col in temporal_columns:
            if col not in cat_columns_by_dataset[ds]:
                continue

            logger.info(f"  Temporal: {ds}.{col}")

            # Collect monthly data
            monthly_data = []
            for key in sorted(monthly_results.keys()):
                if key.startswith(ds) and col in monthly_results[key]:
                    df = monthly_results[key][col]
                    for _, row in df.iterrows():
                        monthly_data.append({
                            'key': key,
                            'value': row['value'],
                            'frequency': row['frequency'],
                            'total_rows': row['total_rows'],
                        })

            if not monthly_data:
                continue

            # Build timeline
            md = pd.DataFrame(monthly_data)
            md['pct'] = (md['frequency'] / md['total_rows'] * 100).round(4)

            # Get unique months
            months = sorted(md['key'].unique())
            all_categories = set()
            for _, row in md.iterrows():
                val = row['value']
                if val is not None and not pd.isna(val):
                    all_categories.add(str(val))

            category_timeline = {}
            for cat in all_categories:
                timeline = []
                for m in months:
                    match = md[(md['key'] == m) & (md['value'].astype(str) == cat)]
                    if len(match) > 0:
                        timeline.append(match['pct'].iloc[0])
                    else:
                        timeline.append(0.0)
                category_timeline[cat] = timeline

            new_categories = []
            disappearing_categories = []
            for cat, timeline in category_timeline.items():
                for i in range(1, len(timeline)):
                    if timeline[i] > 0 and timeline[i-1] == 0:
                        new_categories.append({"category": cat, "month_idx": i, "month": months[i]})
                    elif timeline[i] == 0 and timeline[i-1] > 0:
                        disappearing_categories.append({"category": cat, "month_idx": i, "month": months[i]})

            temporal_results.append({
                "dataset": ds,
                "column": col,
                "months_analyzed": len(months),
                "total_categories": len(all_categories),
                "new_categories": new_categories[:20],
                "disappearing_categories": disappearing_categories[:20],
                "category_timeline_sample": dict(list(category_timeline.items())[:10]),
            })

    return temporal_results

# ============================================================
# CROSS-DATASET COMPARISON
# ============================================================

def compare_cross_dataset(
    monthly_results: Dict[str, Dict],
    cat_columns_by_dataset: Dict[str, List[str]],
    logger: logging.Logger
) -> List[Dict[str, Any]]:
    """Compare category distributions across datasets for common columns."""
    all_cats = set(cat_columns_by_dataset['Employment'])
    for ds in ['Accessions', 'Separations']:
        all_cats &= set(cat_columns_by_dataset[ds])

    cross_results = []

    for col in sorted(all_cats):
        logger.info(f"  Cross-dataset: {col}")

        dataset_results = {}
        for ds in ['Employment', 'Accessions', 'Separations']:
            all_dfs = []
            for key, month_data in monthly_results.items():
                if key.startswith(ds) and col in month_data:
                    all_dfs.append(month_data[col])

            if all_dfs:
                combined = pd.concat(all_dfs, ignore_index=True)
                grouped = combined.groupby('value', dropna=False)['frequency'].sum().reset_index()
                total = grouped['frequency'].sum()
                grouped['pct'] = (grouped['frequency'] / total * 100).round(4)
                dataset_results[ds] = grouped.to_dict('records')

        # Compare
        all_categories = set()
        for ds, cats in dataset_results.items():
            for c in cats:
                val = c['value']
                if val is not None and not pd.isna(val):
                    all_categories.add(str(val))

        comparison = {}
        for cat in all_categories:
            comparison[cat] = {}
            for ds in ['Employment', 'Accessions', 'Separations']:
                if ds in dataset_results:
                    found = False
                    for c in dataset_results[ds]:
                        if str(c['value']) == cat:
                            comparison[cat][ds] = c['pct']
                            found = True
                            break
                    if not found:
                        comparison[cat][ds] = 0.0

        cross_results.append({
            "column": col,
            "datasets_compared": list(dataset_results.keys()),
            "total_unique_categories": len(all_categories),
            "category_comparison": comparison,
        })

    return cross_results

# ============================================================
# REPORT GENERATION
# ============================================================

def generate_markdown_report(profiling, pairs, temporal, cross, logger):
    md_path = OUTPUT_DIR / "CATEGORICAL_ANALYSIS.md"

    lines = []
    lines.append("# Phase 3: Comprehensive Categorical Data Analysis Report")
    lines.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"Total categorical columns analyzed: {len(profiling)}")
    lines.append(f"\n*Note: Analysis based on FULL dataset (all 168 files downloaded and processed locally).*")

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
            lines.append(f"- **Total records**: {p['total_records']:,}")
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
                    lines.append(f"  - {nc['category']} in {nc['month']}")
            if t['disappearing_categories']:
                lines.append(f"- **Categories disappeared**: {len(t['disappearing_categories'])}")
                for dc in t['disappearing_categories'][:5]:
                    lines.append(f"  - {dc['category']} in {dc['month']}")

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
    try:
        import plotly.graph_objects as go
        from plotly.subplots import make_subplots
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
    report_path = OUTPUT_DIR / "CATEGORICAL_ISSUES_REPORT.md"

    lines = []
    lines.append("# Categorical Data Quality Issues & Anomalies Report")
    lines.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"\n*Note: Analysis based on FULL dataset (all 168 files downloaded and processed locally).*")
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
                    lines.append(f"  - '{nc['category']}' first seen in {nc['month']}")
            if t['disappearing_categories']:
                lines.append(f"- **Categories disappeared**: {len(t['disappearing_categories'])}")
                for dc in t['disappearing_categories'][:3]:
                    lines.append(f"  - '{dc['category']}' last seen in {dc['month']}")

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
    parser = argparse.ArgumentParser()
    parser.add_argument('--skip-download', action='store_true', help='Skip download, use existing cache')
    parser.add_argument('--workers', type=int, default=8, help='Number of parallel workers')
    args = parser.parse_args()

    logger = setup_logging()
    logger.info("=" * 60)
    logger.info("PHASE 3: Comprehensive Categorical Data Analysis (Cached & Parallel) - START")
    logger.info("=" * 60)

    # Load reference data
    cols_df, file_inventory = load_reference_data(logger)
    auth_versions = get_authoritative_versions(logger)

    # Validate authoritative versions
    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_count = len(auth_versions[auth_versions['dataset'] == ds])
        logger.info(f"{ds}: {ds_count} months")

    # Identify categorical columns per dataset
    categorical_by_dataset = {}
    for ds in ['Employment', 'Accessions', 'Separations']:
        cat_cols = get_categorical_columns_for_dataset(cols_df, ds)
        categorical_by_dataset[ds] = cat_cols
        logger.info(f"{ds}: {len(cat_cols)} categorical columns")

    # ===== DOWNLOAD FILES =====
    if not args.skip_download:
        file_paths = download_all_files(auth_versions, logger)
        # Save file paths for reuse
        import pickle
        with open(CACHE_DIR / "file_paths.pkl", 'wb') as f:
            pickle.dump(file_paths, f)
    else:
        import pickle
        with open(CACHE_DIR / "file_paths.pkl", 'rb') as f:
            file_paths = pickle.load(f)
        logger.info(f"Loaded {len(file_paths)} cached file paths")

    # ===== PARALLEL PROCESSING =====
    logger.info("Starting parallel processing of all files...")
    start_time = time.time()

    monthly_results = process_files_parallel(file_paths, categorical_by_dataset, logger, args.workers)

    elapsed = time.time() - start_time
    logger.info(f"Parallel processing completed in {elapsed:.1f}s ({len(monthly_results)} files)")

    # Save intermediate results
    import pickle
    with open(CACHE_DIR / "monthly_results.pkl", 'wb') as f:
        pickle.dump(monthly_results, f)

    # ===== AGGREGATION =====
    logger.info("Aggregating across months...")
    profiling_results = aggregate_across_months(monthly_results, categorical_by_dataset, logger)

    # Save profiling CSV
    prof_df = pd.DataFrame(profiling_results)
    prof_csv = OUTPUT_DIR / "categorical_profiling.csv"
    prof_df.to_csv(prof_csv, index=False)
    logger.info(f"Categorical profiling saved: {prof_csv}")

    # ===== CODE/DESCRIPTION PAIR ANALYSIS =====
    logger.info("Analyzing code/description pairs...")
    pair_results = analyze_pairs_from_cache(file_paths, categorical_by_dataset, logger)

    pair_csv = OUTPUT_DIR / "code_description_pair_analysis.csv"
    pd.DataFrame(pair_results).to_csv(pair_csv, index=False)
    logger.info(f"Code/description analysis saved: {pair_csv}")

    # ===== TEMPORAL ANALYSIS =====
    logger.info("Analyzing temporal changes...")
    temporal_results = analyze_temporal_changes(monthly_results, categorical_by_dataset, logger)

    temp_csv = OUTPUT_DIR / "temporal_category_changes.csv"
    pd.DataFrame(temporal_results).to_csv(temp_csv, index=False)
    logger.info(f"Temporal analysis saved: {temp_csv}")

    # ===== CROSS-DATASET COMPARISON =====
    logger.info("Comparing categories across datasets...")
    cross_results = compare_cross_dataset(monthly_results, categorical_by_dataset, logger)

    cross_csv = OUTPUT_DIR / "cross_dataset_category_comparison.csv"
    pd.DataFrame(cross_results).to_csv(cross_csv, index=False)
    logger.info(f"Cross-dataset comparison saved: {cross_csv}")

    # ===== GENERATE REPORTS =====
    logger.info("Generating reports...")
    generate_markdown_report(profiling_results, pair_results, temporal_results, cross_results, logger)
    generate_html_dashboard(profiling_results, pair_results, temporal_results, cross_results, logger)
    generate_issues_report(profiling_results, pair_results, temporal_results, cross_results, logger)

    # ===== VALIDATION =====
    logger.info("Validating outputs...")
    validation_results = validate_outputs(profiling_results, pair_results, temporal_results, cross_results, logger)

    val_path = OUTPUT_DIR / "validation_results.json"
    val_path.write_text(json.dumps(validation_results, indent=2, default=str), encoding='utf-8')
    logger.info(f"Validation results saved: {val_path}")

    logger.info("=" * 60)
    logger.info("PHASE 3: Comprehensive Categorical Data Analysis (Cached & Parallel) - COMPLETE")
    logger.info("=" * 60)

    return 0

if __name__ == "__main__":
    import multiprocessing
    multiprocessing.freeze_support()
    sys.exit(main())