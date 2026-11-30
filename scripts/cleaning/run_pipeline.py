#!/usr/bin/env python
"""
Phase 6: Data Cleaning Pipeline - Main Orchestration.

Processes all 168 monthly Parquet files (56 months × 3 datasets)
through the cleaning rules and validates outputs.
"""

import sys
from pathlib import Path
import pandas as pd
import duckdb
from datetime import datetime

# Add scripts/cleaning to path
sys.path.insert(0, str(Path(__file__).parent))

from utils import (get_duckdb_connection, load_authoritative_versions,
                   get_raw_file_path, get_cleaned_file_path, setup_logging,
                   CLEANED_DIR, REPORTS_DIR)
from cleaning_rules import (get_all_transformations, should_deduplicate,
                            AUTOMATIC_RULES, REVIEW_RULES, DEDUP_RULES)
from validation import (capture_pre_cleaning_baseline, validate_cleaned_file,
                        generate_cleaning_summary, generate_validation_details,
                        write_validation_results)


def process_monthly_file(dataset: str, year: int, month: int, version: int,
                         con: duckdb.DuckDBPyConnection, logger) -> Tuple[Dict, Dict]:
    """Process a single monthly file through the cleaning pipeline."""
    raw_file = get_raw_file_path(dataset, year, month, version)
    cleaned_file = get_cleaned_file_path(dataset, year, month, version)

    logger.info(f"Processing {dataset} {year}{month:02d} v{version}")

    if not raw_file.exists():
        logger.warning(f"Raw file not found: {raw_file}")
        return None, None

    # 1. Capture pre-cleaning baseline
    pre_baseline = capture_pre_cleaning_baseline(dataset, year, month, version, raw_file, con)
    logger.info(f"  Pre: {pre_baseline['total_rows']:,} rows, {pre_baseline['duplicate_rows']:,} duplicates ({pre_baseline['duplicate_pct']:.1f}%)")

    # 2. Build transformations
    transformations = get_all_transformations(dataset, year, month, version, con, raw_file)

    # 3. Get column list from raw file
    cols = con.execute(f"SELECT * FROM read_parquet('{raw_file}') LIMIT 0").description
    col_names = [c[0] for c in cols]

    # 4. Build SELECT clause with transformations
    select_parts = []
    for col in col_names:
        if col in transformations:
            select_parts.append(f"{transformations[col]} as \"{col}\"")
        else:
            select_parts.append(f'"{col}"')

    # Add new columns from transformations that aren't in original
    new_cols = [c for c in transformations.keys() if c not in col_names]
    for col in new_cols:
        select_parts.append(f"{transformations[col]} as \"{col}\"")

    select_clause = ", ".join(select_parts)

    # 5. Build query with or without deduplication
    if should_deduplicate(dataset):
        # Use DISTINCT on all columns (including new ones) to deduplicate
        all_cols = col_names + new_cols
        col_list = ", ".join([f'"{c}"' for c in all_cols])
        query = f"""
            COPY (
                SELECT DISTINCT {select_clause}
                FROM read_parquet('{raw_file}')
            ) TO '{cleaned_file}' (FORMAT PARQUET)
        """
    else:
        query = f"""
            COPY (
                SELECT {select_clause}
                FROM read_parquet('{raw_file}')
            ) TO '{cleaned_file}' (FORMAT PARQUET)
        """

    # 6. Execute cleaning
    try:
        con.execute(query)
        logger.info(f"  Written: {cleaned_file}")
    except Exception as e:
        logger.error(f"  Cleaning failed: {e}")
        return pre_baseline, None

    # 7. Validate cleaned file
    post_validation = validate_cleaned_file(dataset, year, month, version, cleaned_file, con, pre_baseline)
    status = "PASS" if post_validation['overall_pass'] else "FAIL"
    logger.info(f"  Validation: {status}")

    return pre_baseline, post_validation


def main():
    logger = setup_logging("run_pipeline")
    logger.info("=" * 60)
    logger.info("PHASE 6: DATA CLEANING PIPELINE - START")
    logger.info("=" * 60)

    # Load authoritative versions
    auth_versions = load_authoritative_versions()
    logger.info(f"Loaded {len(auth_versions)} authoritative file versions")

    # Initialize DuckDB
    con = get_duckdb_connection()

    # Track all baselines and validations
    all_pre_baselines = []
    all_post_validations = []

    # Process each dataset
    for dataset in ['Employment', 'Accessions', 'Separations']:
        logger.info(f"\n{'='*60}")
        logger.info(f"PROCESSING DATASET: {dataset}")
        logger.info(f"{'='*60}")

        ds_files = auth_versions[auth_versions['dataset'] == dataset]

        for _, row in ds_files.iterrows():
            year, month, version = int(row['year']), int(row['month']), int(row['version'])

            pre, post = process_monthly_file(dataset, year, month, version, con, logger)

            if pre is not None:
                all_pre_baselines.append(pre)
            if post is not None:
                all_post_validations.append(post)

    # Generate validation reports
    logger.info("\n" + "=" * 60)
    logger.info("GENERATING VALIDATION REPORTS")
    logger.info("=" * 60)

    if all_pre_baselines and all_post_validations:
        summary_df = generate_cleaning_summary(all_pre_baselines, all_post_validations)
        detail_df = generate_validation_details(all_post_validations)
        write_validation_results(summary_df, detail_df, all_pre_baselines, all_post_validations)
        logger.info("Validation reports generated successfully")

    con.close()

    logger.info("=" * 60)
    logger.info("PHASE 6: DATA CLEANING PIPELINE - COMPLETE")
    logger.info("=" * 60)

    return 0


if __name__ == "__main__":
    import multiprocessing
    multiprocessing.freeze_support()
    sys.exit(main())