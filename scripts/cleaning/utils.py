#!/usr/bin/env python
"""
Shared utilities for Phase 6 Data Cleaning Pipeline.
"""

import os
import sys
import logging
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional, Any, Tuple
import duckdb
import pandas as pd

# ============================================================
# PATHS
# ============================================================

PROJECT_ROOT = Path(r"E:\step one")
RAW_CACHE_DIR = PROJECT_ROOT / "cache" / "phase3_parquet"
CLEANED_DIR = PROJECT_ROOT / "data" / "cleaned"
REPORTS_DIR = PROJECT_ROOT / "reports" / "cleaning"
LOGS_DIR = PROJECT_ROOT / "logs"

for d in [CLEANED_DIR, REPORTS_DIR, LOGS_DIR]:
    d.mkdir(parents=True, exist_ok=True)

AUTHORITATIVE_VERSIONS_CSV = PROJECT_ROOT / "reports" / "profiling" / "aggregated" / "authoritative_file_versions.csv"
COLUMNS_BY_DATASET_CSV = PROJECT_ROOT / "reports" / "columns_by_dataset.csv"
CLEANING_RULES_CSV = REPORTS_DIR / "cleaning_rules.csv"

# ============================================================
# LOGGING
# ============================================================

def setup_logging(name: str = "cleaning_pipeline") -> logging.Logger:
    log_file = LOGS_DIR / f"{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    logger = logging.getLogger(name)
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

def get_duckdb_connection(memory_limit: str = '4GB', threads: int = 1) -> duckdb.DuckDBPyConnection:
    """Create configured DuckDB connection."""
    con = duckdb.connect()
    con.execute(f"PRAGMA memory_limit='{memory_limit}';")
    con.execute(f"PRAGMA threads={threads};")
    con.execute("INSTALL httpfs; LOAD httpfs;")
    con.execute("PRAGMA preserve_insertion_order=false;")
    return con

# ============================================================
# FILE PATH UTILITIES
# ============================================================

def get_raw_file_path(dataset: str, year: int, month: int, version: int) -> Path:
    """Get path to raw Parquet file."""
    return RAW_CACHE_DIR / f"{dataset}_{year}{month:02d}_{version}.parquet"

def get_cleaned_file_path(dataset: str, year: int, month: int, version: int) -> Path:
    """Get path for cleaned Parquet output."""
    out_dir = CLEANED_DIR / dataset / f"{year}{month:02d}"
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / f"{dataset}_{year}{month:02d}_{version}_cleaned.parquet"

def load_authoritative_versions() -> pd.DataFrame:
    """Load and sort authoritative file versions."""
    df = pd.read_csv(AUTHORITATIVE_VERSIONS_CSV)
    return df.sort_values(['dataset', 'year', 'month']).reset_index(drop=True)

def load_cleaning_rules() -> pd.DataFrame:
    """Load cleaning rules from CSV."""
    return pd.read_csv(CLEANING_RULES_CSV)

# ============================================================
# SCHEMA UTILITIES
# ============================================================

def get_expected_columns(dataset: str) -> List[str]:
    """Get expected column list for a dataset from column inventory."""
    cols_df = pd.read_csv(COLUMNS_BY_DATASET_CSV)
    return cols_df[cols_df['dataset'] == dataset]['column_name'].tolist()

def get_column_types(dataset: str) -> Dict[str, str]:
    """Get expected column types for a dataset."""
    cols_df = pd.read_csv(COLUMNS_BY_DATASET_CSV)
    ds_cols = cols_df[cols_df['dataset'] == dataset]
    # Use the first data_type listed for each column
    return dict(ds_cols.drop_duplicates('column_name')[['column_name', 'data_types']].values)

# ============================================================
# VALIDATION HELPERS
# ============================================================

def validate_schema(con: duckdb.DuckDBPyConnection, file_path: Path, expected_cols: List[str]) -> Dict:
    """Validate Parquet file schema matches expected."""
    result = con.execute(f"DESCRIBE SELECT * FROM read_parquet('{file_path}')").fetchall()
    actual_cols = [r[0] for r in result]
    actual_types = {r[0]: r[1] for r in result}

    missing = set(expected_cols) - set(actual_cols)
    extra = set(actual_cols) - set(expected_cols)

    return {
        'valid': len(missing) == 0 and len(extra) == 0,
        'expected_count': len(expected_cols),
        'actual_count': len(actual_cols),
        'missing_columns': list(missing),
        'extra_columns': list(extra),
        'column_types': actual_types
    }

def count_rows(con: duckdb.DuckDBPyConnection, file_path: Path) -> int:
    """Count rows in Parquet file."""
    return con.execute(f"SELECT COUNT(*) FROM read_parquet('{file_path}')").fetchone()[0]

def count_distinct_rows(con: duckdb.DuckDBPyConnection, file_path: Path) -> int:
    """Count distinct rows in Parquet file using hash-based approach (memory efficient)."""
    # Get column names
    cols = con.execute(f"SELECT * FROM read_parquet('{file_path}') LIMIT 0").description
    col_names = [c[0] for c in cols]
    col_list = ", ".join([f'"{c}"' for c in col_names])
    # Use hash-based distinct count - much more memory efficient than GROUP BY all columns
    return con.execute(f"SELECT COUNT(DISTINCT hash({col_list})) FROM read_parquet('{file_path}')").fetchone()[0]

def get_null_counts(con: duckdb.DuckDBPyConnection, file_path: Path, columns: List[str]) -> Dict[str, int]:
    """Get null counts for specified columns."""
    if not columns:
        return {}
    null_exprs = [f"SUM(CASE WHEN \"{c}\" IS NULL THEN 1 ELSE 0 END) as {c}_nulls" for c in columns]
    query = f"SELECT {', '.join(null_exprs)} FROM read_parquet('{file_path}')"
    result = con.execute(query).fetchone()
    return {c: result[i] for i, c in enumerate(columns)}

def get_numeric_stats(con: duckdb.DuckDBPyConnection, file_path: Path, columns: List[str]) -> Dict[str, Dict]:
    """Get min/max for numerical columns."""
    stats = {}
    for col in columns:
        try:
            result = con.execute(f'SELECT MIN("{col}"), MAX("{col}") FROM read_parquet(\'{file_path}\')').fetchone()
            stats[col] = {'min': result[0], 'max': result[1]}
        except:
            stats[col] = {'min': None, 'max': None}
    return stats

# ============================================================
# TRANSFORMATION HELPERS
# ============================================================

def build_select_clause(columns: List[str], transformations: Dict[str, str]) -> str:
    """Build SELECT clause with optional column transformations.

    Args:
        columns: List of column names
        transformations: Dict of column -> SQL expression (e.g., {"col": "CAST(col AS DOUBLE)"})
    """
    parts = []
    for col in columns:
        if col in transformations:
            parts.append(f'{transformations[col]} as "{col}"')
        else:
            parts.append(f'"{col}"')
    return ", ".join(parts)

def add_traceability_columns(year: int, month: int, version: int, dataset: str) -> Dict[str, str]:
    """Return traceability column expressions."""
    return {
        'source_file': f"'{dataset}_{year}{month:02d}_{version}.parquet'",
        'source_month': f"'{year}{month:02d}'",
        'source_version': str(version)
    }

# ============================================================
# REPORTING
# ============================================================

def write_json_report(data: Dict, filepath: Path):
    """Write JSON report with default=str for non-serializable."""
    filepath.write_text(json.dumps(data, indent=2, default=str), encoding='utf-8')

def append_csv_report(df: pd.DataFrame, filepath: Path, write_header: bool = True):
    """Append DataFrame to CSV report."""
    df.to_csv(filepath, mode='a' if filepath.exists() else 'w', header=write_header, index=False)