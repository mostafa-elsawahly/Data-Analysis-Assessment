#!/usr/bin/env python
"""
Cleaning rule implementations for Phase 6 Data Cleaning Pipeline.

Each rule is implemented as a function that takes a DuckDB connection and
file path, and returns the SQL transformation expressions to apply.
"""

from typing import Dict, List, Optional, Any
from pathlib import Path
import pandas as pd
import duckdb

# Import utilities
import sys
sys.path.insert(0, str(Path(__file__).parent))
from utils import get_duckdb_connection, get_cleaned_file_path, add_traceability_columns


# ============================================================
# RULE IMPLEMENTATIONS
# ============================================================

def rule_cln001_negative_service_years(con: duckdb.DuckDBPyConnection, file_path: Path,
                                        dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-001: Handle negative length_of_service_years in Accessions.
    - Preserve original in length_of_service_years_raw
    - Set negative values to NULL in length_of_service_years
    """
    if dataset != 'Accessions':
        return {}

    return {
        'length_of_service_years_raw': '"length_of_service_years"',
        'length_of_service_years': 'CASE WHEN "length_of_service_years" < 0 THEN NULL ELSE "length_of_service_years" END'
    }


def rule_cln002_pay_dtype_standardization(con: duckdb.DuckDBPyConnection, file_path: Path,
                                           dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-002: Standardize annualized_adjusted_basic_pay to DOUBLE across all datasets.
    """
    return {
        'annualized_adjusted_basic_pay': 'CAST("annualized_adjusted_basic_pay" AS DOUBLE)'
    }


def rule_cln003_deduplicate(con: duckdb.DuckDBPyConnection, file_path: Path,
                            dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-003/004/005: Deduplicate exact rows within monthly file.
    This is handled at the query level (SELECT DISTINCT), not column transformation.
    Returns empty dict - deduplication is applied in the main pipeline.
    """
    return {}


def rule_cln006_code_columns_metadata(con: duckdb.DuckDBPyConnection, file_path: Path,
                                       dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-006: Code columns kept as VARCHAR - no transformation needed.
    Metadata documentation handled separately.
    """
    return {}


def rule_cln007_zero_inflation_doc(con: duckdb.DuckDBPyConnection, file_path: Path,
                                    dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-007: Zero-inflated Accessions service years - documentation only.
    """
    return {}


def rule_cln008_pay_temporal_flags(con: duckdb.DuckDBPyConnection, file_path: Path,
                                    dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-008: Flag temporal anomalies in Accessions annualized_adjusted_basic_pay.
    Anomalous months from Phase 5: 202601 (mean), 202301, 202502, 202504 (count)
    """
    if dataset != 'Accessions':
        return {}

    ym = f"{year}{month:02d}"
    # Months with sudden mean changes
    mean_anomaly_months = {'202601'}
    # Months with sudden count changes
    count_anomaly_months = {'202301', '202502', '202504'}

    flag_parts = []
    if ym in mean_anomaly_months:
        flag_parts.append("'sudden_mean_change'")
    if ym in count_anomaly_months:
        flag_parts.append("'sudden_count_change'")

    if flag_parts:
        flag_expr = f"CASE WHEN 1=1 THEN {flag_parts[0]} ELSE 'normal' END"
        # Use array_concat approach for multiple flags
        if len(flag_parts) > 1:
            flag_expr = f"CASE WHEN 1=1 THEN array[{', '.join(flag_parts)}] ELSE array['normal'] END"
    else:
        flag_expr = "'normal'"

    return {
        'pay_temporal_flag': flag_expr
    }


def rule_cln009_los_temporal_flags(con: duckdb.DuckDBPyConnection, file_path: Path,
                                    dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-009: Flag temporal anomalies in Accessions length_of_service_years.
    Anomalous months from Phase 5: 202205, 202207, 202208, 202210, 202307, 202401, 202402, 202408, 202409
    """
    if dataset != 'Accessions':
        return {}

    ym = f"{year}{month:02d}"
    mean_anomaly_months = {'202205', '202207', '202208', '202210', '202307', '202401', '202402', '202408', '202409'}

    if ym in mean_anomaly_months:
        flag_expr = "'sudden_mean_change'"
    else:
        flag_expr = "'normal'"

    return {
        'los_temporal_flag': flag_expr
    }


def rule_cln010_separations_count_temporal_flags(con: duckdb.DuckDBPyConnection, file_path: Path,
                                                  dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-010: Flag temporal anomalies in Separations count.
    Anomalous months from Phase 5: 202206, 202210, 202212
    """
    if dataset != 'Separations':
        return {}

    ym = f"{year}{month:02d}"
    count_anomaly_months = {'202206', '202210', '202212'}

    if ym in count_anomaly_months:
        flag_expr = "'sudden_count_change'"
    else:
        flag_expr = "'normal'"

    return {
        'count_temporal_flag': flag_expr
    }


def rule_cln011_appt_missing_indicator(con: duckdb.DuckDBPyConnection, file_path: Path,
                                        dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-011: Add missingness indicator for appointment_not_to_exceed_date (Accessions).
    """
    if dataset != 'Accessions':
        return {}

    return {
        'appt_not_to_exceed_missing': 'CASE WHEN "appointment_not_to_exceed_date" IS NULL THEN true ELSE false END'
    }


def rule_cln012_pathways_missing_indicator(con: duckdb.DuckDBPyConnection, file_path: Path,
                                            dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-012: Add missingness indicator for pathways_group (Accessions).
    """
    if dataset != 'Accessions':
        return {}

    return {
        'pathways_group_missing': 'CASE WHEN "pathways_group" IS NULL THEN true ELSE false END'
    }


def rule_cln013_geo_missing_indicators(con: duckdb.DuckDBPyConnection, file_path: Path,
                                        dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-013: Add missingness indicators for geographic fields.
    Fields: consolidated_statistical_area, consolidated_statistical_area_code,
            core_based_statistical_area, core_based_statistical_area_code,
            duty_station_city, duty_station_code, duty_station_county,
            duty_station_county_code, duty_station_country, duty_station_country_code,
            duty_station_state_country_territory_code, locality_pay_area, locality_pay_area_code
    """
    geo_fields = [
        'consolidated_statistical_area', 'consolidated_statistical_area_code',
        'core_based_statistical_area', 'core_based_statistical_area_code',
        'duty_station_city', 'duty_station_code', 'duty_station_county',
        'duty_station_county_code', 'duty_station_country', 'duty_station_country_code',
        'duty_station_state_country_territory_code', 'locality_pay_area', 'locality_pay_area_code'
    ]

    transformations = {}
    for field in geo_fields:
        transformations[f'{field}_missing'] = f'CASE WHEN "{field}" IS NULL THEN true ELSE false END'

    return transformations


def rule_cln014_pay_zero_indicator(con: duckdb.DuckDBPyConnection, file_path: Path,
                                    dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-014: Add zero indicator for annualized_adjusted_basic_pay.
    """
    return {
        'pay_zero_indicator': 'CASE WHEN "annualized_adjusted_basic_pay" = 0 THEN true ELSE false END'
    }


def rule_cln015_schema_consistency(con: duckdb.DuckDBPyConnection, file_path: Path,
                                    dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-015: Schema consistency - handled at pipeline level (column ordering, type enforcement).
    """
    return {}


def rule_cln016_traceability(con: duckdb.DuckDBPyConnection, file_path: Path,
                              dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-016: Add source traceability columns.
    """
    return add_traceability_columns(year, month, version, dataset)


def rule_cln017_los_skewness_doc(con: duckdb.DuckDBPyConnection, file_path: Path,
                                  dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-017: Accessions service years skewness - documentation only.
    """
    return {}


def rule_cln018_sep_los_extreme_flag(con: duckdb.DuckDBPyConnection, file_path: Path,
                                      dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-018: Flag extreme length_of_service_years in Separations (>50 years).
    """
    if dataset != 'Separations':
        return {}

    return {
        'los_extreme_flag': 'CASE WHEN "length_of_service_years" > 50 THEN true ELSE false END'
    }


def rule_cln019_emp_los_doc(con: duckdb.DuckDBPyConnection, file_path: Path,
                             dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-019: Employment service years skewness - documentation only.
    """
    return {}


def rule_cln020_cross_dataset_doc(con: duckdb.DuckDBPyConnection, file_path: Path,
                                   dataset: str, year: int, month: int, version: int) -> Dict[str, str]:
    """
    CLN-020: Cross-dataset population differences - documentation only.
    """
    return {}


# ============================================================
# RULE REGISTRY
# ============================================================

# Automatic rules (applied without review)
AUTOMATIC_RULES = [
    ('CLN-001', rule_cln001_negative_service_years),
    ('CLN-002', rule_cln002_pay_dtype_standardization),
    ('CLN-006', rule_cln006_code_columns_metadata),
    ('CLN-007', rule_cln007_zero_inflation_doc),
    ('CLN-011', rule_cln011_appt_missing_indicator),
    ('CLN-012', rule_cln012_pathways_missing_indicator),
    ('CLN-013', rule_cln013_geo_missing_indicators),
    ('CLN-014', rule_cln014_pay_zero_indicator),
    ('CLN-015', rule_cln015_schema_consistency),
    ('CLN-016', rule_cln016_traceability),
    ('CLN-017', rule_cln017_los_skewness_doc),
    ('CLN-019', rule_cln019_emp_los_doc),
    ('CLN-020', rule_cln020_cross_dataset_doc),
]

# Rules requiring review (flags only, no value changes)
REVIEW_RULES = [
    ('CLN-008', rule_cln008_pay_temporal_flags),
    ('CLN-009', rule_cln009_los_temporal_flags),
    ('CLN-010', rule_cln010_separations_count_temporal_flags),
    ('CLN-018', rule_cln018_sep_los_extreme_flag),
]

# Deduplication rules (handled separately in pipeline)
DEDUP_RULES = [
    ('CLN-003', rule_cln003_deduplicate),
    ('CLN-004', rule_cln003_deduplicate),
    ('CLN-005', rule_cln003_deduplicate),
]

ALL_RULES = AUTOMATIC_RULES + REVIEW_RULES + DEDUP_RULES


def get_all_transformations(dataset: str, year: int, month: int, version: int,
                            con: duckdb.DuckDBPyConnection, file_path: Path) -> Dict[str, str]:
    """Get all column transformations for a dataset/month."""
    transformations = {}

    # Apply automatic rules
    for rule_id, rule_func in AUTOMATIC_RULES:
        try:
            result = rule_func(con, file_path, dataset, year, month, version)
            transformations.update(result)
        except Exception as e:
            print(f"Warning: Rule {rule_id} failed for {dataset} {year}{month:02d}: {e}")

    # Apply review rules (flags only)
    for rule_id, rule_func in REVIEW_RULES:
        try:
            result = rule_func(con, file_path, dataset, year, month, version)
            transformations.update(result)
        except Exception as e:
            print(f"Warning: Review Rule {rule_id} failed for {dataset} {year}{month:02d}: {e}")

    return transformations


def should_deduplicate(dataset: str) -> bool:
    """Check if dataset has deduplication rules."""
    return dataset in ['Employment', 'Accessions', 'Separations']