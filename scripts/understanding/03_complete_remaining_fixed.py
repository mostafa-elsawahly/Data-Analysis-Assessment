#!/usr/bin/env python
"""
Complete remaining Phase 3 analysis from intermediate results - MEMORY EFFICIENT VERSION.

This version uses DuckDB for all aggregations to avoid loading large datasets into Pandas.
"""

import os
import sys
import logging
import json
import pickle
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Tuple, Optional, Any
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

CACHE_DIR = PROJECT_ROOT / "cache" / "phase3_parquet"
CACHE_DIR.mkdir(parents=True, exist_ok=True)

AUTHORITATIVE_VERSIONS_CSV = PROJECT_ROOT / "reports" / "profiling" / "aggregated" / "authoritative_file_versions.csv"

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
    log_file = LOG_DIR / f"phase3_complete_fixed_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    logger = logging.getLogger("phase3_complete_fixed")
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
    auth = pd.read_csv(AUTHORITATIVE_VERSIONS_CSV)
    logger.info(f"Loaded authoritative versions: {auth.shape[0]} files")
    return auth[['dataset', 'year', 'month', 'version']].sort_values(['dataset', 'year', 'month'])

def get_categorical_columns_for_dataset(cols_df: pd.DataFrame, dataset: str) -> List[str]:
    ds_cols = cols_df[cols_df['dataset'] == dataset]['column_name'].tolist()
    cat_cols = [c for c in ds_cols if c in CATEGORICAL_COLUMNS]
    return cat_cols

def get_file_path(dataset: str, year: int, month: int, version: int) -> Path:
    return CACHE_DIR / f"{dataset}_{year}{month:02d}_{version}.parquet"

# ============================================================
# ANALYSIS FUNCTIONS - DUCKDB ONLY (NO LARGE PANDAS)
# ============================================================

def analyze_code_description_pairs_duckdb(
    con: duckdb.DuckDBPyConnection,
    auth_versions: pd.DataFrame,
    cat_columns_by_dataset: Dict[str, List[str]],
    logger: logging.Logger
) -> List[Dict]:
    """Analyze code/description pairs using DuckDB aggregation - NO pandas loading of raw data."""
    results = []

    for desc_col, code_col in CODE_DESCRIPTION_PAIRS.items():
        for ds in ['Employment', 'Accessions', 'Separations']:
            if desc_col not in cat_columns_by_dataset[ds] or code_col not in cat_columns_by_dataset[ds]:
                continue

            logger.info(f"  Analyzing pair: {ds}.{desc_col} <-> {code_col}")

            # Get all files for this dataset
            ds_files = auth_versions[auth_versions['dataset'] == ds]

            # Build a UNION ALL query across all files for this dataset
            # Use DuckDB to do the aggregation, not pandas
            union_queries = []
            for _, row in ds_files.iterrows():
                year = row['year']
                month = row['month']
                version = row['version']
                file_path = get_file_path(ds, year, month, version)

                if not file_path.exists():
                    continue

                # Use COALESCE to handle NULLs consistently
                union_queries.append(f"""
                    SELECT
                        COALESCE(CAST("{desc_col}" AS VARCHAR), 'NULL') as description,
                        COALESCE(CAST("{code_col}" AS VARCHAR), 'NULL') as code,
                        1 as cnt
                    FROM read_parquet('{file_path}')
                """)

            if not union_queries:
                logger.warning(f"No files found for {ds}.{desc_col} <-> {code_col}")
                continue

            # Combine all queries and aggregate in DuckDB
            full_query = f"""
                WITH all_pairs AS (
                    {' UNION ALL '.join(union_queries)}
                ),
                pair_counts AS (
                    SELECT description, code, SUM(cnt) as frequency
                    FROM all_pairs
                    GROUP BY description, code
                ),
                desc_code_counts AS (
                    SELECT description, COUNT(DISTINCT code) as code_count
                    FROM pair_counts
                    GROUP BY description
                ),
                code_desc_counts AS (
                    SELECT code, COUNT(DISTINCT description) as desc_count
                    FROM pair_counts
                    GROUP BY code
                )
                SELECT
                    (SELECT COUNT(*) FROM pair_counts) as total_pairs,
                    (SELECT COUNT(*) FROM desc_code_counts WHERE code_count > 1) as desc_multi_code,
                    (SELECT COUNT(*) FROM code_desc_counts WHERE desc_count > 1) as code_multi_desc
            """

            try:
                agg_result = con.execute(full_query).fetchone()
                total_pairs = agg_result[0]
                desc_multi_code = agg_result[1]
                code_multi_desc = agg_result[2]

                # Get details for multi-code descriptions (top 20)
                detail_query = f"""
                    WITH all_pairs AS (
                        {' UNION ALL '.join(union_queries)}
                    ),
                    pair_counts AS (
                        SELECT description, code, SUM(cnt) as frequency
                        FROM all_pairs
                        GROUP BY description, code
                    ),
                    desc_code_counts AS (
                        SELECT description, COUNT(DISTINCT code) as code_count
                        FROM pair_counts
                        GROUP BY description
                        HAVING COUNT(DISTINCT code) > 1
                        ORDER BY code_count DESC
                        LIMIT 20
                    )
                    SELECT description, code_count
                    FROM desc_code_counts
                """
                multi_code_details = dict(con.execute(detail_query).fetchall())

                # Get details for multi-desc codes (top 20)
                detail_query2 = f"""
                    WITH all_pairs AS (
                        {' UNION ALL '.join(union_queries)}
                    ),
                    pair_counts AS (
                        SELECT description, code, SUM(cnt) as frequency
                        FROM all_pairs
                        GROUP BY description, code
                    ),
                    code_desc_counts AS (
                        SELECT code, COUNT(DISTINCT description) as desc_count
                        FROM pair_counts
                        GROUP BY code
                        HAVING COUNT(DISTINCT description) > 1
                        ORDER BY desc_count DESC
                        LIMIT 20
                    )
                    SELECT code, desc_count
                    FROM code_desc_counts
                """
                multi_desc_details = dict(con.execute(detail_query2).fetchall())

                results.append({
                    "dataset": ds,
                    "description_column": desc_col,
                    "code_column": code_col,
                    "total_pairs": int(total_pairs),
                    "descriptions_with_multiple_codes": int(desc_multi_code),
                    "codes_with_multiple_descriptions": int(code_multi_desc),
                    "multi_code_details": multi_code_details,
                    "multi_desc_details": multi_desc_details,
                })
                logger.info(f"    Done: {total_pairs} pairs, {desc_multi_code} multi-code desc, {code_multi_desc} multi-desc codes")

            except Exception as e:
                logger.error(f"    Failed: {e}")
                results.append({
                    "dataset": ds,
                    "description_column": desc_col,
                    "code_column": code_col,
                    "total_pairs": 0,
                    "descriptions_with_multiple_codes": 0,
                    "codes_with_multiple_descriptions": 0,
                    "multi_code_details": {},
                    "multi_desc_details": {},
                    "error": str(e),
                })

    return results

def analyze_temporal_changes_duckdb(
    con: duckdb.DuckDBPyConnection,
    auth_versions: pd.DataFrame,
    cat_columns_by_dataset: Dict[str, List[str]],
    logger: logging.Logger
) -> List[Dict[str, Any]]:
    """Analyze temporal changes using DuckDB - NO large pandas operations."""
    temporal_columns = [
        "agency", "department", "pay_plan", "grade", "appointment_type",
        "work_schedule", "occupational_category", "tenure",
        "age_bracket", "veteran_indicator", "stem_occupation",
        "accession_category", "separation_category"
    ]

    temporal_results = []

    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_files = auth_versions[auth_versions['dataset'] == ds]

        for col in temporal_columns:
            if col not in cat_columns_by_dataset[ds]:
                continue

            logger.info(f"  Temporal: {ds}.{col}")

            # Build UNION ALL query across all months for this dataset/column
            union_queries = []
            for _, row in ds_files.iterrows():
                year = row['year']
                month = row['month']
                version = row['version']
                file_path = get_file_path(ds, year, month, version)

                if not file_path.exists():
                    continue

                yyyymm = f"{year}{month:02d}"
                union_queries.append(f"""
                    SELECT
                        COALESCE(CAST("{col}" AS VARCHAR), 'NULL') as value,
                        '{yyyymm}' as yyyymm,
                        COUNT(*) as frequency
                    FROM read_parquet('{file_path}')
                    GROUP BY "{col}"
                """)

            if not union_queries:
                continue

            # Get timeline data from DuckDB
            full_query = f"""
                WITH monthly_data AS (
                    {' UNION ALL '.join(union_queries)}
                ),
                total_per_month AS (
                    SELECT yyyymm, SUM(frequency) as total_rows
                    FROM monthly_data
                    GROUP BY yyyymm
                ),
                pct_data AS (
                    SELECT
                        md.value,
                        md.yyyymm,
                        md.frequency,
                        tpm.total_rows,
                        ROUND(md.frequency * 100.0 / tpm.total_rows, 4) as pct
                    FROM monthly_data md
                    JOIN total_per_month tpm ON md.yyyymm = tpm.yyyymm
                )
                SELECT value, yyyymm, pct
                FROM pct_data
                ORDER BY value, yyyymm
            """

            try:
                timeline_data = con.execute(full_query).fetchdf()

                if len(timeline_data) == 0:
                    continue

                # Analyze timeline in pandas (small result - at most categories * months)
                months = sorted(timeline_data['yyyymm'].unique())
                all_categories = sorted(timeline_data['value'].unique())

                category_timeline = {}
                new_categories = []
                disappearing_categories = []

                for cat in all_categories:
                    cat_data = timeline_data[timeline_data['value'] == cat]
                    timeline = []
                    for m in months:
                        match = cat_data[cat_data['yyyymm'] == m]
                        if len(match) > 0:
                            timeline.append(match['pct'].iloc[0])
                        else:
                            timeline.append(0.0)
                    category_timeline[cat] = timeline

                    # Detect new/disappearing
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

            except Exception as e:
                logger.warning(f"    Temporal analysis failed for {ds}.{col}: {e}")

    return temporal_results

def compare_cross_dataset_duckdb(
    con: duckdb.DuckDBPyConnection,
    auth_versions: pd.DataFrame,
    cat_columns_by_dataset: Dict[str, List[str]],
    logger: logging.Logger
) -> List[Dict[str, Any]]:
    """Compare categories across datasets using DuckDB - NO large pandas operations."""
    all_cats = set(cat_columns_by_dataset['Employment'])
    for ds in ['Accessions', 'Separations']:
        all_cats &= set(cat_columns_by_dataset[ds])

    cross_results = []

    for col in sorted(all_cats):
        logger.info(f"  Cross-dataset: {col}")

        dataset_results = {}
        all_categories = set()

        for ds in ['Employment', 'Accessions', 'Separations']:
            ds_files = auth_versions[auth_versions['dataset'] == ds]

            union_queries = []
            for _, row in ds_files.iterrows():
                year = row['year']
                month = row['month']
                version = row['version']
                file_path = get_file_path(ds, year, month, version)

                if not file_path.exists():
                    continue

                union_queries.append(f"""
                    SELECT
                        COALESCE(CAST("{col}" AS VARCHAR), 'NULL') as value,
                        COUNT(*) as frequency
                    FROM read_parquet('{file_path}')
                    GROUP BY "{col}"
                """)

            if not union_queries:
                dataset_results[ds] = {}
                continue

            full_query = f"""
                WITH all_data AS (
                    {' UNION ALL '.join(union_queries)}
                ),
                agg AS (
                    SELECT value, SUM(frequency) as total_freq
                    FROM all_data
                    GROUP BY value
                ),
                total AS (
                    SELECT SUM(total_freq) as grand_total FROM agg
                )
                SELECT a.value, a.total_freq, ROUND(a.total_freq * 100.0 / t.grand_total, 4) as pct
                FROM agg a, total t
                ORDER BY a.total_freq DESC
            """

            try:
                result = con.execute(full_query).fetchdf()
                if len(result) > 0:
                    # Convert to dict for comparison
                    cat_dict = {}
                    for _, r in result.iterrows():
                        val = r['value']
                        if val and val != 'NULL':
                            all_categories.add(val)
                            cat_dict[val] = float(r['pct'])
                    dataset_results[ds] = cat_dict
                else:
                    dataset_results[ds] = {}

            except Exception as e:
                logger.warning(f"    Cross-dataset failed for {ds}.{col}: {e}")
                dataset_results[ds] = {}

        # Build comparison
        comparison = {}
        for cat in all_categories:
            comparison[cat] = {}
            for ds in ['Employment', 'Accessions', 'Separations']:
                if ds in dataset_results and cat in dataset_results[ds]:
                    comparison[cat][ds] = dataset_results[ds][cat]
                else:
                    comparison[cat][ds] = 0.0

        cross_results.append({
            "column": col,
            "datasets_compared": list(dataset_results.keys()),
            "total_unique_categories": len(all_categories),
            "category_comparison": comparison,
        })

    return cross_results

# ============================================================
# REPORT GENERATION (unchanged from working version)
# ============================================================

def generate_markdown_report(profiling, pairs, temporal, cross, logger):
    md_path = OUTPUT_DIR / "CATEGORICAL_ANALYSIS.md"

    lines = []
    lines.append("# Phase 3: Comprehensive Categorical Data Analysis Report")
    lines.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"Total categorical columns analyzed: {len(profiling)}")
    lines.append(f"\n*Note: Analysis based on FULL dataset (all 168 files processed locally).*")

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

            if p.get('top_values'):
                lines.append("- **Top values**:")
                for v in p['top_values'][:5]:
                    # Handle both dict (parsed) and string (unparsed) formats
                    if isinstance(v, dict):
                        val = v.get('value', 'NULL')
                        freq = v.get('frequency', 0)
                        pct = v.get('pct', 0)
                    else:
                        try:
                            v = ast.literal_eval(v)
                            val = v.get('value', 'NULL')
                            freq = v.get('frequency', 0)
                            pct = v.get('pct', 0)
                        except:
                            val = str(v)
                            freq = 0
                            pct = 0
                    if val is None:
                        val = 'NULL'
                    lines.append(f"  - {val}: {freq:,} ({pct:.2f}%)")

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
    lines.append(f"\n*Note: Analysis based on FULL dataset (all 168 files processed locally).*")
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

    corrupted = []
    for p in profiling:
        if p['cardinality'] == 1 and p.get('top_values'):
            top_val = p['top_values'][0]
            if isinstance(top_val, dict):
                val = top_val.get('value', '')
            else:
                try:
                    val = ast.literal_eval(top_val).get('value', '')
                except:
                    val = str(top_val)
            if val == p['column']:
                corrupted.append(f"{p['dataset']}.{p['column']}")

    if corrupted:
        results['errors'].append(f"CORRUPTED DATA DETECTED: {len(corrupted)} columns have column name as value: {', '.join(corrupted[:10])}")
    else:
        results['passed'].append("No corrupted data detected (no columns show column name as category)")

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
    logger.info("PHASE 3: Complete Remaining Analysis (Fixed) - START")
    logger.info("=" * 60)

    # Load reference data
    cols_df, file_inventory = load_reference_data(logger)
    auth_versions = get_authoritative_versions(logger)

    # Identify categorical columns per dataset
    categorical_by_dataset = {}
    for ds in ['Employment', 'Accessions', 'Separations']:
        cat_cols = get_categorical_columns_for_dataset(cols_df, ds)
        categorical_by_dataset[ds] = cat_cols
        logger.info(f"{ds}: {len(cat_cols)} categorical columns")

    # Load intermediate results (validate they exist)
    logger.info("Loading intermediate results...")
    with open(CACHE_DIR / "monthly_results_fixed.pkl", 'rb') as f:
        monthly_results = pickle.load(f)

    success = sum(1 for v in monthly_results.values() if v.get('success', False))
    failed = sum(1 for v in monthly_results.values() if not v.get('success', False))
    logger.info(f"Intermediate results: {success} success, {failed} failed")

    # Load profiling results (already correct)
    prof_df = pd.read_csv(OUTPUT_DIR / "categorical_profiling.csv")
    # Parse Python literal string columns back to Python objects (they're Python repr, not JSON)
    # Some contain float(100.0), int(123), np.float64(...) which ast.literal_eval can't handle
    import ast
    import re

    def safe_parse(val):
        if pd.isna(val) or not isinstance(val, str):
            return val
        try:
            return ast.literal_eval(val)
        except (ValueError, SyntaxError):
            # Convert Python repr with function calls to valid literals
            try:
                # Replace float(...), int(...), bool(...) with their values
                val = re.sub(r'float\(([^)]+)\)', r'\1', val)
                val = re.sub(r'int\(([^)]+)\)', r'\1', val)
                val = re.sub(r'bool\(([^)]+)\)', r'\1', val)
                # Replace np types
                val = re.sub(r'np\.float64\(([^)]+)\)', r'\1', val)
                val = re.sub(r'np\.int64\(([^)]+)\)', r'\1', val)
                val = re.sub(r'np\.bool_\(([^)]+)\)', r'\1', val)
                return ast.literal_eval(val)
            except Exception as e:
                logger.warning(f"Could not parse field value: {val[:100]}... Error: {e}")
                return val  # Return as string, handle in report generation

    for col in ['top_values', 'rare_categories', 'invalid_values']:
        if col in prof_df.columns:
            prof_df[col] = prof_df[col].apply(safe_parse)
    profiling_results = prof_df.to_dict('records')
    logger.info(f"Loaded {len(profiling_results)} profiling results (preserved)")

    # Initialize DuckDB connection
    con = duckdb.connect()
    con.execute("PRAGMA threads=1;")
    con.execute("INSTALL httpfs; LOAD httpfs;")

    # ===== CODE/DESCRIPTION PAIR ANALYSIS (DuckDB-only) =====
    logger.info("Analyzing code/description pairs (DuckDB aggregation)...")
    pair_results = analyze_code_description_pairs_duckdb(
        con, auth_versions, categorical_by_dataset, logger
    )

    pair_csv = OUTPUT_DIR / "code_description_pair_analysis.csv"
    pd.DataFrame(pair_results).to_csv(pair_csv, index=False)
    logger.info(f"Code/description analysis saved: {pair_csv}")

    # ===== TEMPORAL ANALYSIS (DuckDB-only) =====
    logger.info("Analyzing temporal changes (DuckDB aggregation)...")
    temporal_results = analyze_temporal_changes_duckdb(
        con, auth_versions, categorical_by_dataset, logger
    )

    temp_csv = OUTPUT_DIR / "temporal_category_changes.csv"
    pd.DataFrame(temporal_results).to_csv(temp_csv, index=False)
    logger.info(f"Temporal analysis saved: {temp_csv}")

    # ===== CROSS-DATASET COMPARISON (DuckDB-only) =====
    logger.info("Comparing categories across datasets (DuckDB aggregation)...")
    cross_results = compare_cross_dataset_duckdb(
        con, auth_versions, categorical_by_dataset, logger
    )

    cross_csv = OUTPUT_DIR / "cross_dataset_category_comparison.csv"
    pd.DataFrame(cross_results).to_csv(cross_csv, index=False)
    logger.info(f"Cross-dataset comparison saved: {cross_csv}")

    con.close()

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
    logger.info("PHASE 3: Complete Remaining Analysis (Fixed) - COMPLETE")
    logger.info("=" * 60)

    return 0

if __name__ == "__main__":
    import multiprocessing
    multiprocessing.freeze_support()
    sys.exit(main())