#!/usr/bin/env python
"""
Phase 1: Cross-Month Aggregated Profiling

This script aggregates the per-file profiling data (already completed for all 168 files)
into cross-month statistics per column per dataset.

Key features:
- Reuses existing profiling CSV (no re-scanning of Parquet files)
- Handles file version selection (latest version per dataset-month)
- Computes aggregated statistics: mean, min, max, std, trends
- Identifies data quality indicators and anomalies
- Generates CSV, Markdown, and HTML (Plotly) outputs
- Validates against existing inventory

Author: Data Understanding Pipeline
"""

import os
import sys
import logging
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Tuple, Optional, Any

import pandas as pd
import numpy as np

# ============================================================
# CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(r"E:\step one")
PROFILING_CSV = PROJECT_ROOT / "reports" / "profiling" / "all_datasets_profiling.csv"
FILE_INVENTORY_CSV = PROJECT_ROOT / "reports" / "file_inventory.csv"
COLUMNS_BY_DATASET_CSV = PROJECT_ROOT / "reports" / "columns_by_dataset.csv"

OUTPUT_DIR = PROJECT_ROOT / "reports" / "profiling" / "aggregated"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

HTML_DIR = PROJECT_ROOT / "reports" / "html"
HTML_DIR.mkdir(parents=True, exist_ok=True)

LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

# ============================================================
# LOGGING SETUP
# ============================================================

def setup_logging() -> logging.Logger:
    """Configure logging to file and console."""
    log_file = LOG_DIR / f"phase1_aggregation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

    logger = logging.getLogger("phase1_aggregation")
    logger.setLevel(logging.DEBUG)

    # Clear existing handlers
    logger.handlers.clear()

    # File handler (detailed)
    fh = logging.FileHandler(log_file, encoding='utf-8')
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(logging.Formatter(
        '%(asctime)s | %(levelname)-8s | %(name)s | %(funcName)s:%(lineno)d | %(message)s'
    ))

    # Console handler (summary)
    ch = logging.StreamHandler(sys.stdout)
    ch.setLevel(logging.INFO)
    ch.setFormatter(logging.Formatter('%(levelname)-8s | %(message)s'))

    logger.addHandler(fh)
    logger.addHandler(ch)

    return logger


# ============================================================
# UTILITY FUNCTIONS
# ============================================================

def validate_file_exists(path: Path, description: str, logger: logging.Logger) -> bool:
    """Validate that a required file exists."""
    if not path.exists():
        logger.error(f"{description} not found: {path}")
        return False
    logger.info(f"Found {description}: {path}")
    return True


def load_profiling_data(logger: logging.Logger) -> pd.DataFrame:
    """Load and validate the existing profiling CSV."""
    logger.info("Loading profiling data...")
    df = pd.read_csv(PROFILING_CSV)

    # Validate expected columns
    expected_cols = [
        'dataset', 'year', 'month', 'source_file', 'source_path',
        'column', 'data_type', 'inventory_row_count', 'actual_row_count',
        'row_count_match', 'null_count', 'null_pct', 'blank_count',
        'blank_pct', 'approx_distinct_count'
    ]
    missing = set(expected_cols) - set(df.columns)
    if missing:
        logger.warning(f"Missing expected columns: {missing}")

    logger.info(f"Loaded profiling data: {df.shape[0]} rows, {df.shape[1]} columns")
    logger.info(f"Datasets: {df['dataset'].unique().tolist()}")
    logger.info(f"Year range: {df['year'].min()} - {df['year'].max()}")
    logger.info(f"Months per year: {df.groupby('year')['month'].nunique().to_dict()}")

    return df


def load_file_inventory(logger: logging.Logger) -> pd.DataFrame:
    """Load and validate the file inventory CSV."""
    logger.info("Loading file inventory...")
    df = pd.read_csv(FILE_INVENTORY_CSV)

    # Extract version from filename
    df['version'] = df['file_name'].str.extract(r'_(\d+)\.parquet$').astype(int)

    logger.info(f"Loaded file inventory: {df.shape[0]} files")
    logger.info(f"Version distribution:\n{df.groupby(['dataset', 'year', 'version']).size().reset_index(name='count')}")

    return df


def select_authoritative_version(inventory: pd.DataFrame, logger: logging.Logger) -> pd.DataFrame:
    """
    For each dataset-year-month, select the authoritative version.
    Strategy: highest version number (assuming higher = latest revision).
    """
    logger.info("Selecting authoritative version per dataset-month...")

    # For each dataset-year-month, keep the row with highest version
    authoritative = inventory.loc[
        inventory.groupby(['dataset', 'year', 'month'])['version'].idxmax()
    ].copy()

    # Log version selections
    version_counts = authoritative.groupby(['dataset', 'year', 'version']).size().reset_index(name='count')
    logger.info(f"Selected versions:\n{version_counts}")

    # Check for duplicates (should not happen with idxmax)
    dup_check = authoritative.groupby(['dataset', 'year', 'month']).size()
    if (dup_check > 1).any():
        logger.warning("Duplicate dataset-year-month combinations found after version selection!")

    return authoritative[['dataset', 'year', 'month', 'file_name', 'version', 'row_count', 'file_size_mb']]


def compute_fiscal_year(row: pd.Series) -> int:
    """Compute federal fiscal year (Oct-Sep)."""
    year = row['year']
    month = row['month']
    return year + 1 if month >= 10 else year


def add_time_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Add calendar and fiscal year identifiers."""
    df = df.copy()
    df['calendar_year'] = df['year']
    df['calendar_month'] = df['month']
    df['calendar_ym'] = df['year'] * 100 + df['month']
    df['fiscal_year'] = df.apply(compute_fiscal_year, axis=1)
    df['fiscal_month'] = ((df['month'] - 10) % 12) + 1  # Oct=1, Sep=12
    df['fiscal_ym'] = df['fiscal_year'] * 100 + df['fiscal_month']
    df['period'] = pd.to_datetime(dict(year=df['year'], month=df['month'], day=1))
    return df


# ============================================================
# AGGREGATION FUNCTIONS
# ============================================================

def aggregate_column_monthly(profiling: pd.DataFrame, logger: logging.Logger) -> pd.DataFrame:
    """
    Compute monthly aggregated statistics per column per dataset.
    This is the core aggregation: one row per dataset, year, month, column.
    """
    logger.info("Computing monthly column aggregations...")

    # Ensure time columns
    profiling = add_time_columns(profiling)

    # Group by dataset, time, column
    group_cols = ['dataset', 'year', 'month', 'calendar_ym', 'fiscal_year', 'fiscal_month', 'fiscal_ym', 'column', 'data_type']

    monthly = profiling.groupby(group_cols).agg(
        # Row count (should be same for all columns in a file)
        row_count=('actual_row_count', 'first'),
        # Null statistics
        null_count=('null_count', 'sum'),
        null_pct=('null_pct', 'mean'),
        # Blank statistics
        blank_count=('blank_count', 'sum'),
        blank_pct=('blank_pct', 'mean'),
        # Distinct count (approximate)
        distinct_count=('approx_distinct_count', 'mean'),
        # File reference
        source_file=('source_file', 'first')
    ).reset_index()

    # Add completeness indicator
    monthly['completeness_pct'] = 100 - monthly['null_pct']

    # Add data quality flags
    monthly['high_null_flag'] = monthly['null_pct'] > 50
    monthly['very_high_null_flag'] = monthly['null_pct'] > 90
    monthly['all_null_flag'] = monthly['null_pct'] == 100
    monthly['all_distinct_flag'] = monthly['distinct_count'] >= monthly['row_count'] * 0.95

    logger.info(f"Monthly aggregations: {monthly.shape[0]} rows")
    return monthly


def aggregate_column_cross_month(monthly: pd.DataFrame, logger: logging.Logger) -> pd.DataFrame:
    """
    Compute cross-month aggregated statistics per column per dataset.
    One row per dataset, column.
    """
    logger.info("Computing cross-month column aggregations...")

    group_cols = ['dataset', 'column', 'data_type']

    cross_month = monthly.groupby(group_cols).agg(
        # Monthly coverage
        months_covered=('month', 'nunique'),
        years_covered=('year', 'nunique'),

        # Row count statistics
        avg_monthly_rows=('row_count', 'mean'),
        min_monthly_rows=('row_count', 'min'),
        max_monthly_rows=('row_count', 'max'),
        std_monthly_rows=('row_count', 'std'),
        total_rows=('row_count', 'sum'),

        # Null statistics
        avg_null_pct=('null_pct', 'mean'),
        min_null_pct=('null_pct', 'min'),
        max_null_pct=('null_pct', 'max'),
        std_null_pct=('null_pct', 'std'),
        null_trend=('null_pct', lambda x: x.iloc[-1] - x.iloc[0] if len(x) > 1 else 0),

        # Blank statistics
        avg_blank_pct=('blank_pct', 'mean'),
        max_blank_pct=('blank_pct', 'max'),

        # Distinct count statistics
        avg_distinct_count=('distinct_count', 'mean'),
        min_distinct_count=('distinct_count', 'min'),
        max_distinct_count=('distinct_count', 'max'),
        std_distinct_count=('distinct_count', 'std'),
        distinct_trend=('distinct_count', lambda x: x.iloc[-1] - x.iloc[0] if len(x) > 1 else 0),

        # Data quality flags (any month)
        any_high_null=('high_null_flag', 'any'),
        any_very_high_null=('very_high_null_flag', 'any'),
        any_all_null=('all_null_flag', 'any'),
        any_all_distinct=('all_distinct_flag', 'any'),

        # Stability indicators
        null_pct_cv=('null_pct', lambda x: x.std() / x.mean() * 100 if x.mean() > 0 else 0),
        distinct_cv=('distinct_count', lambda x: x.std() / x.mean() * 100 if x.mean() > 0 else 0),
    ).reset_index()

    # Round numeric columns
    numeric_cols = cross_month.select_dtypes(include=[np.number]).columns
    cross_month[numeric_cols] = cross_month[numeric_cols].round(4)

    # Add quality score (0-100)
    cross_month['quality_score'] = compute_quality_score(cross_month)

    # Add missingness category
    cross_month['missingness_category'] = categorize_missingness(cross_month['avg_null_pct'])

    # Add stability category
    cross_month['null_stability'] = categorize_stability(cross_month['null_pct_cv'])

    logger.info(f"Cross-month aggregations: {cross_month.shape[0]} rows")
    return cross_month


def compute_quality_score(df: pd.DataFrame) -> pd.Series:
    """
    Compute a 0-100 data quality score per column.
    Factors: completeness, stability, validity indicators.
    """
    score = 100.0

    # Penalize for null percentage (linear penalty up to 50 points)
    score -= df['avg_null_pct'].clip(upper=50)

    # Penalize for instability (CV > 20% = unstable)
    score -= (df['null_pct_cv'].clip(upper=100) * 0.2)

    # Penalize for all-null months
    score -= df['any_all_null'].astype(int) * 10

    # Penalize for very high null
    score -= df['any_very_high_null'].astype(int) * 5

    # Bonus for stability
    score += (df['null_pct_cv'] < 5).astype(int) * 5

    return score.clip(0, 100).round(1)


def categorize_missingness(null_pct: pd.Series) -> pd.Series:
    """Categorize columns by average missingness level."""
    return pd.cut(
        null_pct,
        bins=[-0.1, 0, 1, 5, 10, 25, 50, 75, 90, 100],
        labels=[
            'Complete (0%)', 'Minimal (0-1%)', 'Low (1-5%)', 'Moderate (5-10%)',
            'High (10-25%)', 'Very High (25-50%)', 'Extreme (50-75%)',
            'Nearly Empty (75-90%)', 'Empty (90-100%)'
        ]
    )


def categorize_stability(cv: pd.Series) -> pd.Series:
    """Categorize columns by null percentage coefficient of variation."""
    return pd.cut(
        cv,
        bins=[-0.1, 1, 5, 10, 20, 50, 100, np.inf],
        labels=[
            'Very Stable (<1%)', 'Stable (1-5%)', 'Moderately Stable (5-10%)',
            'Somewhat Variable (10-20%)', 'Variable (20-50%)',
            'Highly Variable (50-100%)', 'Extremely Variable (>100%)'
        ]
    )


def aggregate_dataset_monthly(monthly: pd.DataFrame, logger: logging.Logger) -> pd.DataFrame:
    """
    Compute dataset-level monthly summary (one row per dataset per month).
    """
    logger.info("Computing dataset-level monthly summaries...")

    # Get unique dataset-month combinations with row counts
    dataset_monthly = monthly.drop_duplicates(
        subset=['dataset', 'year', 'month', 'calendar_ym', 'fiscal_year', 'fiscal_month', 'fiscal_ym', 'row_count']
    ).copy()

    # Add column-level aggregates per dataset-month
    col_agg = monthly.groupby(['dataset', 'year', 'month']).agg(
        total_columns=('column', 'nunique'),
        cols_with_nulls=('null_count', lambda x: (x > 0).sum()),
        cols_high_null=('high_null_flag', 'sum'),
        cols_all_null=('all_null_flag', 'sum'),
        avg_null_pct=('null_pct', 'mean'),
        max_null_pct=('null_pct', 'max'),
        avg_distinct_count=('distinct_count', 'mean'),
    ).reset_index()

    dataset_monthly = dataset_monthly.merge(col_agg, on=['dataset', 'year', 'month'], how='left')

    # Add completeness
    dataset_monthly['avg_completeness_pct'] = 100 - dataset_monthly['avg_null_pct']

    logger.info(f"Dataset monthly summaries: {dataset_monthly.shape[0]} rows")
    return dataset_monthly


def aggregate_cross_dataset_comparison(cross_month: pd.DataFrame, logger: logging.Logger) -> pd.DataFrame:
    """
    Compare common columns across datasets.
    """
    logger.info("Computing cross-dataset column comparison...")

    # Identify common columns
    common_cols = set(cross_month[cross_month['dataset'] == 'Employment']['column']) & \
                  set(cross_month[cross_month['dataset'] == 'Accessions']['column']) & \
                  set(cross_month[cross_month['dataset'] == 'Separations']['column'])

    logger.info(f"Common columns across all 3 datasets: {len(common_cols)}")

    # Filter to common columns
    common_df = cross_month[cross_month['column'].isin(common_cols)].copy()

    # Pivot for comparison
    pivot_null = common_df.pivot_table(
        index='column', columns='dataset', values='avg_null_pct', aggfunc='first'
    ).reset_index()
    pivot_null.columns.name = None
    pivot_null = pivot_null.rename(columns={
        'Employment': 'emp_null_pct', 'Accessions': 'acc_null_pct', 'Separations': 'sep_null_pct'
    })

    pivot_distinct = common_df.pivot_table(
        index='column', columns='dataset', values='avg_distinct_count', aggfunc='first'
    ).reset_index()
    pivot_distinct.columns.name = None
    pivot_distinct = pivot_distinct.rename(columns={
        'Employment': 'emp_distinct', 'Accessions': 'acc_distinct', 'Separations': 'sep_distinct'
    })

    pivot_quality = common_df.pivot_table(
        index='column', columns='dataset', values='quality_score', aggfunc='first'
    ).reset_index()
    pivot_quality.columns.name = None
    pivot_quality = pivot_quality.rename(columns={
        'Employment': 'emp_quality', 'Accessions': 'acc_quality', 'Separations': 'sep_quality'
    })

    # Merge
    comparison = pivot_null.merge(pivot_distinct, on='column').merge(pivot_quality, on='column')

    # Add differences
    comparison['null_pct_range'] = comparison[['emp_null_pct', 'acc_null_pct', 'sep_null_pct']].max(axis=1) - \
                                   comparison[['emp_null_pct', 'acc_null_pct', 'sep_null_pct']].min(axis=1)
    comparison['max_null_pct'] = comparison[['emp_null_pct', 'acc_null_pct', 'sep_null_pct']].max(axis=1)

    # Add data types
    dtypes = common_df[['column', 'data_type']].drop_duplicates()
    comparison = comparison.merge(dtypes, on='column', how='left')

    logger.info(f"Cross-dataset comparison: {comparison.shape[0]} columns")
    return comparison


# ============================================================
# OUTPUT GENERATION
# ============================================================

def save_csv(df: pd.DataFrame, path: Path, logger: logging.Logger, description: str):
    """Save DataFrame to CSV with logging."""
    df.to_csv(path, index=False)
    logger.info(f"Saved {description}: {path} ({df.shape[0]} rows, {df.shape[1]} cols)")


def generate_markdown_report(
    cross_month: pd.DataFrame,
    dataset_monthly: pd.DataFrame,
    cross_dataset: pd.DataFrame,
    authoritative_files: pd.DataFrame,
    logger: logging.Logger
) -> str:
    """Generate comprehensive Markdown report."""

    lines = []
    lines.append("# Phase 1: Cross-Month Aggregated Profiling Report")
    lines.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"Source: {PROFILING_CSV.name} ({cross_month['dataset'].nunique()} datasets, 168 files)")

    # Dataset overview
    lines.append("\n## Dataset Overview")
    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_cross = cross_month[cross_month['dataset'] == ds]
        ds_monthly = dataset_monthly[dataset_monthly['dataset'] == ds]
        lines.append(f"\n### {ds}")
        lines.append(f"- **Columns**: {ds_cross['column'].nunique()}")
        lines.append(f"- **Months covered**: {ds_monthly['month'].nunique()} months ({ds_monthly['year'].min()}-{ds_monthly['year'].max()})")
        lines.append(f"- **Total rows (all months)**: {ds_monthly['row_count'].sum():,}")
        lines.append(f"- **Avg monthly rows**: {ds_monthly['row_count'].mean():,.0f}")
        lines.append(f"- **Avg null %**: {ds_cross['avg_null_pct'].mean():.2f}%")
        lines.append(f"- **Avg quality score**: {ds_cross['quality_score'].mean():.1f}")

    # Missingness summary
    lines.append("\n## Missingness Categories (Cross-Month Average)")
    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_cross = cross_month[cross_month['dataset'] == ds]
        cat_counts = ds_cross['missingness_category'].value_counts().sort_index()
        lines.append(f"\n### {ds}")
        for cat, count in cat_counts.items():
            lines.append(f"- {cat}: {count} columns")

    # Top problematic columns
    lines.append("\n## Top Columns by Average Null Percentage")
    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_cross = cross_month[cross_month['dataset'] == ds]
        top = ds_cross.nlargest(10, 'avg_null_pct')[['column', 'data_type', 'avg_null_pct', 'quality_score', 'missingness_category']]
        lines.append(f"\n### {ds}")
        lines.append(top.to_markdown(index=False))

    # Stability issues
    lines.append("\n## Columns with High Null Variability (CV > 20%)")
    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_cross = cross_month[cross_month['dataset'] == ds]
        unstable = ds_cross[ds_cross['null_pct_cv'] > 20].nlargest(10, 'null_pct_cv')
        if len(unstable) > 0:
            lines.append(f"\n### {ds} ({len(unstable)} columns)")
            lines.append(unstable[['column', 'avg_null_pct', 'null_pct_cv', 'min_null_pct', 'max_null_pct']].to_markdown(index=False))
        else:
            lines.append(f"\n### {ds}: None")

    # Cross-dataset comparison
    lines.append("\n## Cross-Dataset Comparison (Common Columns)")
    lines.append(f"\nCommon columns analyzed: {len(cross_dataset)}")

    # Highest divergence
    top_div = cross_dataset.nlargest(10, 'null_pct_range')
    lines.append("\n### Top 10 Columns by Null % Divergence Across Datasets")
    lines.append(top_div[['column', 'data_type', 'emp_null_pct', 'acc_null_pct', 'sep_null_pct', 'null_pct_range']].to_markdown(index=False))

    # Version selection
    lines.append("\n## File Version Selection")
    lines.append("Authoritative version per dataset-month (highest version number selected):")
    version_summary = authoritative_files.groupby(['dataset', 'year', 'version']).size().reset_index(name='months')
    lines.append(version_summary.to_markdown(index=False))

    # Fiscal year note
    lines.append("\n## Fiscal Year Alignment")
    lines.append("Reports include both Calendar Year (Jan-Dec) and Federal Fiscal Year (Oct-Sep) identifiers.")
    lines.append("Fiscal Year = Calendar Year + 1 for months Oct-Dec.")

    return "\n".join(lines)


def generate_html_dashboard(
    cross_month: pd.DataFrame,
    monthly: pd.DataFrame,
    dataset_monthly: pd.DataFrame,
    cross_dataset: pd.DataFrame,
    logger: logging.Logger
) -> str:
    """Generate interactive HTML dashboard using Plotly."""

    try:
        import plotly.graph_objects as go
        from plotly.subplots import make_subplots
        import plotly.io as pio
    except ImportError:
        logger.warning("Plotly not available, skipping HTML dashboard")
        return ""

    logger.info("Generating HTML dashboard...")

    # Create subplots
    fig = make_subplots(
        rows=3, cols=2,
        subplot_titles=(
            "Monthly Row Counts by Dataset",
            "Average Null % by Dataset",
            "Missingness Category Distribution",
            "Quality Score Distribution",
            "Null % Trend (Employment Top 10)",
            "Cross-Dataset Null % Comparison"
        ),
        specs=[
            [{"type": "scatter"}, {"type": "bar"}],
            [{"type": "bar"}, {"type": "histogram"}],
            [{"type": "scatter"}, {"type": "bar"}]
        ],
        vertical_spacing=0.1,
        horizontal_spacing=0.1
    )

    colors = {'Employment': '#1f77b4', 'Accessions': '#ff7f0e', 'Separations': '#2ca02c'}

    # 1. Monthly Row Counts
    for ds in ['Employment', 'Accessions', 'Separations']:
        dm = dataset_monthly[dataset_monthly['dataset'] == ds].sort_values('calendar_ym')
        fig.add_trace(
            go.Scatter(x=dm['calendar_ym'].astype(str), y=dm['row_count'],
                      mode='lines+markers', name=f'{ds} Rows',
                      line=dict(color=colors[ds]), showlegend=True),
            row=1, col=1
        )

    # 2. Average Null % by Dataset (bar)
    avg_null = cross_month.groupby('dataset')['avg_null_pct'].mean().reset_index()
    fig.add_trace(
        go.Bar(x=avg_null['dataset'], y=avg_null['avg_null_pct'],
               marker_color=[colors[d] for d in avg_null['dataset']],
               name='Avg Null %', showlegend=False),
        row=1, col=2
    )

    # 3. Missingness Category Distribution
    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_cross = cross_month[cross_month['dataset'] == ds]
        cat_counts = ds_cross['missingness_category'].value_counts().sort_index()
        fig.add_trace(
            go.Bar(x=cat_counts.index.astype(str), y=cat_counts.values,
                   name=ds, marker_color=colors[ds], showlegend=False),
            row=2, col=1
        )

    # 4. Quality Score Distribution
    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_cross = cross_month[cross_month['dataset'] == ds]
        fig.add_trace(
            go.Histogram(x=ds_cross['quality_score'], name=ds,
                        marker_color=colors[ds], opacity=0.7,
                        nbinsx=20, showlegend=False),
            row=2, col=2
        )

    # 5. Null % Trend for Employment Top 10 problematic columns
    emp_cross = cross_month[cross_month['dataset'] == 'Employment']
    top10_cols = emp_cross.nlargest(10, 'avg_null_pct')['column'].tolist()
    # Use the monthly detail data which has calendar_ym
    monthly_emp = monthly[(monthly['dataset'] == 'Employment') &
                           (monthly['column'].isin(top10_cols))]
    for col in top10_cols[:5]:  # Limit to 5 for readability
        col_data = monthly_emp[monthly_emp['column'] == col].sort_values('calendar_ym')
        fig.add_trace(
            go.Scatter(x=col_data['calendar_ym'].astype(str), y=col_data['null_pct'],
                      mode='lines+markers', name=col, showlegend=True),
            row=3, col=1
        )

    # 6. Cross-Dataset Null % Comparison (common columns, top 10 divergence)
    top_div = cross_dataset.nlargest(10, 'null_pct_range')
    fig.add_trace(
        go.Bar(x=top_div['column'], y=top_div['emp_null_pct'],
               name='Employment', marker_color=colors['Employment'], showlegend=True),
        row=3, col=2
    )
    fig.add_trace(
        go.Bar(x=top_div['column'], y=top_div['acc_null_pct'],
               name='Accessions', marker_color=colors['Accessions'], showlegend=True),
        row=3, col=2
    )
    fig.add_trace(
        go.Bar(x=top_div['column'], y=top_div['sep_null_pct'],
               name='Separations', marker_color=colors['Separations'], showlegend=True),
        row=3, col=2
    )

    # Update layout
    fig.update_layout(
        height=1200,
        title_text="Phase 1: Cross-Month Aggregated Profiling Dashboard",
        title_x=0.5,
        barmode='group',
        template='plotly_white',
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
    )

    # Update x-axis labels
    fig.update_xaxes(tickangle=45)

    # Save HTML
    html_path = HTML_DIR / "phase1_aggregated_dashboard.html"
    fig.write_html(html_path, include_plotlyjs='cdn', full_html=True)

    logger.info(f"HTML dashboard saved: {html_path}")
    return str(html_path)


# ============================================================
# VALIDATION
# ============================================================

def validate_outputs(
    cross_month: pd.DataFrame,
    monthly: pd.DataFrame,
    dataset_monthly: pd.DataFrame,
    cross_dataset: pd.DataFrame,
    authoritative_files: pd.DataFrame,
    profiling: pd.DataFrame,
    logger: logging.Logger
) -> Dict[str, Any]:
    """Validate generated outputs against source data."""

    logger.info("Validating outputs...")
    results = {'passed': [], 'warnings': [], 'errors': []}

    # Check 1: All 168 files accounted for in authoritative_files
    expected_files = 168
    actual_files = len(authoritative_files)
    if actual_files == expected_files:
        results['passed'].append(f"All {expected_files} files represented in authoritative version selection")
    else:
        results['errors'].append(f"File count mismatch: expected {expected_files}, got {actual_files}")

    # Check 2: All dataset-month combinations covered
    expected_months = 56 * 3  # 56 months per dataset * 3 datasets
    actual_months = len(dataset_monthly)
    if actual_months == expected_months:
        results['passed'].append(f"All {expected_months} dataset-month combinations covered")
    else:
        results['warnings'].append(f"Dataset-month coverage: expected {expected_months}, got {actual_months}")

    # Check 3: Column counts match columns_by_dataset
    cols_ref = pd.read_csv(COLUMNS_BY_DATASET_CSV)
    for ds in ['Employment', 'Accessions', 'Separations']:
        ref_cols = set(cols_ref[cols_ref['dataset'] == ds]['column_name'])
        gen_cols = set(cross_month[cross_month['dataset'] == ds]['column'])
        if ref_cols == gen_cols:
            results['passed'].append(f"{ds}: Column set matches reference ({len(ref_cols)} columns)")
        else:
            missing = ref_cols - gen_cols
            extra = gen_cols - ref_cols
            if missing:
                results['errors'].append(f"{ds}: Missing columns vs reference: {missing}")
            if extra:
                results['warnings'].append(f"{ds}: Extra columns vs reference: {extra}")

    # Check 4: No duplicate dataset-month-column in monthly detail
    dup_check = monthly.groupby(['dataset', 'year', 'month', 'column']).size()
    if (dup_check > 1).any():
        results['errors'].append(f"Duplicate dataset-month-column combinations found: {(dup_check > 1).sum()}")
    else:
        results['passed'].append("No duplicate dataset-month-column combinations in monthly detail")

    # Check 5: Row counts consistent with file inventory
    inv = pd.read_csv(FILE_INVENTORY_CSV)
    for ds in ['Employment', 'Accessions', 'Separations']:
        inv_total = inv[inv['dataset'] == ds]['row_count'].sum()
        gen_total = dataset_monthly[dataset_monthly['dataset'] == ds]['row_count'].sum()
        if inv_total == gen_total:
            results['passed'].append(f"{ds}: Total row count matches inventory ({inv_total:,})")
        else:
            results['warnings'].append(f"{ds}: Row count mismatch: inventory={inv_total:,}, generated={gen_total:,}")

    # Check 6: Quality scores in valid range
    if cross_month['quality_score'].between(0, 100).all():
        results['passed'].append("All quality scores in valid range [0, 100]")
    else:
        results['errors'].append("Some quality scores outside valid range")

    # Check 7: Null percentages in valid range
    if cross_month['avg_null_pct'].between(0, 100).all():
        results['passed'].append("All null percentages in valid range [0, 100]")
    else:
        results['errors'].append("Some null percentages outside valid range")

    # Check 8: Cross-month covers all columns from monthly
    monthly_cols = monthly.groupby(['dataset', 'column']).size().reset_index(name='count')
    cross_cols = cross_month[['dataset', 'column']].drop_duplicates()
    if len(monthly_cols) == len(cross_cols):
        results['passed'].append(f"Column coverage complete: {len(cross_cols)} dataset-column combinations")
    else:
        results['warnings'].append(f"Column coverage mismatch: monthly={len(monthly_cols)}, cross_month={len(cross_cols)}")

    # Log results
    for msg in results['passed']:
        logger.info(f"✓ PASS: {msg}")
    for msg in results['warnings']:
        logger.warning(f"⚠ WARN: {msg}")
    for msg in results['errors']:
        logger.error(f"✗ FAIL: {msg}")

    return results


# ============================================================
# MAIN EXECUTION
# ============================================================

def main():
    """Main execution function for Phase 1."""
    logger = setup_logging()
    logger.info("=" * 60)
    logger.info("PHASE 1: Cross-Month Aggregated Profiling - START")
    logger.info("=" * 60)

    # Validate inputs
    if not validate_file_exists(PROFILING_CSV, "Profiling CSV", logger):
        sys.exit(1)
    if not validate_file_exists(FILE_INVENTORY_CSV, "File Inventory CSV", logger):
        sys.exit(1)
    if not validate_file_exists(COLUMNS_BY_DATASET_CSV, "Columns by Dataset CSV", logger):
        sys.exit(1)

    # Load data
    profiling = load_profiling_data(logger)
    file_inventory = load_file_inventory(logger)

    # Select authoritative versions
    authoritative_files = select_authoritative_version(file_inventory, logger)

    # ============================================================
    # AGGREGATION PIPELINE
    # ============================================================

    # 1. Monthly column aggregations (per file per column)
    monthly = aggregate_column_monthly(profiling, logger)

    # 2. Cross-month column aggregations (per dataset per column)
    cross_month = aggregate_column_cross_month(monthly, logger)

    # 3. Dataset-level monthly summaries
    dataset_monthly = aggregate_dataset_monthly(monthly, logger)

    # 4. Cross-dataset comparison
    cross_dataset = aggregate_cross_dataset_comparison(cross_month, logger)

    # ============================================================
    # OUTPUT GENERATION
    # ============================================================

    # CSV outputs
    save_csv(cross_month, OUTPUT_DIR / "column_cross_month_summary.csv", logger,
             "Cross-month column summary")
    save_csv(monthly, OUTPUT_DIR / "column_monthly_detail.csv", logger,
             "Monthly column detail")
    save_csv(dataset_monthly, OUTPUT_DIR / "dataset_monthly_summary.csv", logger,
             "Dataset monthly summary")
    save_csv(cross_dataset, OUTPUT_DIR / "cross_dataset_column_comparison.csv", logger,
             "Cross-dataset column comparison")
    save_csv(authoritative_files, OUTPUT_DIR / "authoritative_file_versions.csv", logger,
             "Authoritative file versions")

    # Markdown report
    md_report = generate_markdown_report(
        cross_month, dataset_monthly, cross_dataset, authoritative_files, logger
    )
    md_path = OUTPUT_DIR / "PHASE1_AGGREGATION_REPORT.md"
    md_path.write_text(md_report, encoding='utf-8')
    logger.info(f"Markdown report saved: {md_path}")

    # HTML dashboard
    html_path = generate_html_dashboard(cross_month, monthly, dataset_monthly, cross_dataset, logger)

    # Validation
    validation_results = validate_outputs(
        cross_month, monthly, dataset_monthly, cross_dataset, authoritative_files, profiling, logger
    )

    # Save validation results
    val_path = OUTPUT_DIR / "validation_results.json"
    val_path.write_text(json.dumps(validation_results, indent=2, default=str), encoding='utf-8')
    logger.info(f"Validation results saved: {val_path}")

    # Summary
    logger.info("=" * 60)
    logger.info("PHASE 1: Cross-Month Aggregated Profiling - COMPLETE")
    logger.info("=" * 60)
    logger.info(f"Outputs written to: {OUTPUT_DIR}")
    logger.info(f"HTML dashboard: {html_path}")
    logger.info(f"Validation: {len(validation_results['passed'])} passed, "
                f"{len(validation_results['warnings'])} warnings, "
                f"{len(validation_results['errors'])} errors")

    if validation_results['errors']:
        logger.error("VALIDATION ERRORS FOUND - Review before proceeding")
        sys.exit(1)

    return 0


if __name__ == "__main__":
    sys.exit(main())