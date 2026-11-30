# Phase 6: Data Cleaning Strategy

**Project**: OPM Federal Workforce Data Analysis
**Phase**: 6 - Data Cleaning
**Date**: 2026-11-30
**Source**: Phase 5 Data Quality Assessment (270 issues)

---

## 1. Overview

This document defines the cleaning strategy for the three OPM datasets (Employment, Accessions, Separations) spanning January 2022 – August 2026 (56 months, 168 monthly Parquet files).

**Guiding Principles**:
- Raw Parquet files remain **untouched**.
- No record deletion without explicit, documented justification.
- No arbitrary imputation of missing values.
- Preserve original values via `_raw` or indicator columns where transformations occur.
- Full source traceability (file, month, version) for every cleaned record.
- Memory-efficient processing (DuckDB, streaming per monthly file).

---

## 2. Issue Classification Summary (from 270 Phase 5 Issues)

| Category | Count | Actionable for Cleaning | Requires Review | Preserve (Legitimate) |
|----------|-------|------------------------|-----------------|----------------------|
| Duplicate Records | 168 | 168 (exact-row dedup per month) | 0 | 0 |
| Schema/Data Type | 36 | 1 (pay dtype standardization) | 35 (metadata only) | 0 |
| Domain Violation | 1 | 1 (negative service years) | 0 | 0 |
| Missingness | 8 | 0 (indicators only) | 8 | 0 |
| Temporal Anomaly | 49 | 0 (flags only) | 49 | 0 |
| Numerical Anomaly | 6 | 0 (flags only) | 3 | 3 |
| Cross-Dataset Consistency | 2 | 0 (documentation only) | 2 | 0 |

**Total Actionable Cleaning Rules**: 20 (defined in `cleaning_rules.csv`)

---

## 3. Cleaning Rules by Priority

### Priority 1: Critical - Data Integrity

| Rule | Issue | Action |
|------|-------|--------|
| CLN-001 | Negative `length_of_service_years` in Accessions (7 records) | Flag → set to NULL; preserve original in `_raw` column |
| CLN-002 | `annualized_adjusted_basic_pay` dtype inconsistency | Cast all to DOUBLE |
| CLN-003/004/005 | Exact-row duplicates (42.6M total across datasets) | Deduplicate per monthly file (keep first) |

### Priority 2: Standardization - Schema Consistency

| Rule | Issue | Action |
|------|-------|--------|
| CLN-006 | 35 code columns as VARCHAR | Keep VARCHAR; add categorical metadata |
| CLN-015 | Schema consistency across 56 monthly files | Enforce consistent column order/names/types |
| CLN-016 | Source traceability | Add `source_file`, `source_month`, `source_version` |

### Priority 3: Documentation - Legitimate Characteristics

| Rule | Issue | Action |
|------|-------|--------|
| CLN-007 | Zero-inflated Accessions service years (71.8%) | Document; no cleaning |
| CLN-017/018/019 | High skewness in service years | Document; flag extremes only |
| CLN-020 | Cross-dataset population differences | Document context |

### Priority 4: Awareness - Flags for Downstream

| Rule | Issue | Action |
|------|-------|--------|
| CLN-008/009/010 | Temporal anomalies (MoM shifts) | Add `_temporal_flag` columns |
| CLN-011/012/013 | High missingness (conditional/expected) | Add `_missing` indicator columns |
| CLN-014 | Zero pay values | Add `zero_indicator` column |

---

## 4. Detailed Rule Specifications

See `cleaning_rules.csv` for full 20-rule registry with:
- Rule ID, Dataset, Columns, Issue Addressed
- Cleaning Method, Justification, Expected Impact
- Risk, Validation Method, Action Type (Automatic / Requires Review)

---

## 5. Pipeline Architecture

### Directory Structure
```
scripts/cleaning/
├── cleaning_rules.py      # Rule definitions & application logic
├── run_pipeline.py        # Main orchestration
├── validation.py          # Pre/post validation checks
└── utils.py               # Shared utilities (DuckDB, paths, logging)
```

### Processing Flow
```
For each dataset (Employment, Accessions, Separations):
  For each month (56 months):
    1. Read authoritative Parquet file
    2. Apply cleaning rules (vectorized DuckDB)
    3. Write cleaned Parquet to data/cleaned/{dataset}/{year}{month}/
    4. Validate output
  5. Generate dataset-level validation summary
```

### Memory Management
- Process **one monthly file at a time** (streaming)
- Use DuckDB for all transformations (no Pandas full-load)
- Employment files ~2M rows each → fits in DuckDB memory limit (4GB)

---

## 6. Output Conventions

### Cleaned Data Location
```
data/cleaned/
├── Employment/
│   ├── 202201/employment_202201_v4_cleaned.parquet
│   ├── ...
│   └── 202608/employment_202608_v1_cleaned.parquet
├── Accessions/
│   ├── 202201/accessions_202201_v4_cleaned.parquet
│   └── ...
└── Separations/
    ├── 202201/separations_202201_v4_cleaned.parquet
    └── ...
```

### Added Columns (per rule)
| Rule | Added Columns |
|------|---------------|
| CLN-001 | `length_of_service_years_raw` (original), `length_of_service_years_cleaned` |
| CLN-002 | `annualized_adjusted_basic_pay` recast to DOUBLE |
| CLN-003/004/005 | No new columns (rows removed) |
| CLN-008 | `pay_temporal_flag` (values: 'normal', 'sudden_mean_change', 'sudden_count_change') |
| CLN-009 | `los_temporal_flag` |
| CLN-010 | `count_temporal_flag` |
| CLN-011 | `appt_not_to_exceed_missing` (boolean) |
| CLN-012 | `pathways_group_missing` (boolean) |
| CLN-013 | `geo_missing` (boolean) per geographic field |
| CLN-014 | `pay_zero_indicator` (boolean) |
| CLN-016 | `source_file`, `source_month`, `source_version` |
| CLN-018 | `los_extreme_flag` (boolean, e.g., >50 years) |

---

## 7. Validation Strategy

### Pre-Cleaning Baseline (per dataset/month)
- Record count
- Column schemas & dtypes
- Null counts per column
- Duplicate row count
- Min/max for numerical columns

### Post-Cleaning Checks
- Record count (expected reduction from dedup)
- Schema consistency across all 56 months
- No negative `length_of_service_years` in cleaned column
- All `_raw` columns preserved
- All traceability columns populated
- All indicator/flag columns present and boolean
- Numerical ranges preserved (except CLN-001 NULLs)

### Output Reports
| File | Purpose |
|------|---------|
| `reports/cleaning/cleaning_summary.csv` | Record counts before/after per dataset/month |
| `reports/cleaning/cleaning_validation.csv` | Detailed validation checks per rule |
| `reports/cleaning/CLEANING_REPORT.md` | Narrative summary |
| `reports/cleaning/validation_results.json` | PASS/WARN/FAIL status |

---

## 8. Deferred / Requiring Confirmation

| Rule | Reason |
|------|--------|
| CLN-008/009/010 | Temporal flags only — no value changes without domain confirmation |
| CLN-018 | Extreme Separations service years (>50) flagged for review; could be rehires or data errors |
| CLN-011/012/013 | Missingness indicators added — no imputation without business rule |
| CLN-014 | Zero pay indicator — domain clarification needed on unpaid positions |

---

## 9. Risks & Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Exact dedup removes legitimate distinct records | Low | High | Validate key column distinct counts unchanged; spot-check samples |
| Negative service years correction loses information | None | None | Original preserved in `_raw` column |
| Schema enforcement breaks downstream | Low | Medium | Test with sample of 3 months first; CI validation |
| Temporal flags misinterpret real changes | Medium | Low | Flags are metadata only; no value modification |
| Memory pressure on large Employment files | Low | High | Process one file at a time; DuckDB 4GB limit |

---

## 10. Next Steps

1. Implement `scripts/cleaning/` modules
2. Run pipeline on all 168 monthly files
3. Generate validation reports
4. Review `REQUIRES REVIEW` flags with domain experts
5. Freeze cleaned dataset for Phase 7 (Data Warehouse)