# Data Source Documentation

## Project
**OPM Federal Workforce Data Analysis** — Phases 1–6

## Data Source
**U.S. Office of Personnel Management (OPM)** — Federal Workforce Data

## Datasets
Three primary datasets provided by OPM, covering the federal civilian workforce:

| Dataset | Description | Records (Raw) | Period |
|---------|-------------|---------------|--------|
| **Employment** | Monthly snapshot of all federal employees (status, demographics, pay, location, occupation) | ~123M | Jan 2022 – Aug 2026 |
| **Accessions** | New hires and rehires (accession actions, appointment types, pathways) | ~1.17M | Jan 2022 – Aug 2026 |
| **Separations** | Separations from federal service (retirements, resignations, removals) | ~1.24M | Jan 2022 – Aug 2026 |

## Date Coverage
- **Start**: January 2022
- **End**: August 2026
- **Frequency**: Monthly files (56 months)
- **Total monthly files**: 168 (56 months × 3 datasets)

## Data Acquisition
- **Method**: Direct download from OPM data portal / provided assessment package
- **Format**: Parquet (converted from original CSV/ZIP in Phase 3)
- **Authoritative versions**: Determined in Phase 1 profiling — highest version per dataset/month
- **Storage**: 
  - Raw Parquet cache: `cache/phase3_parquet/` (not committed)
  - Cleaned output: `data/cleaned/{dataset}/{YYYYMM}/` (not committed)

## Access Instructions
1. **OPM Public Data Portal**: Visit [OPM Data](https://www.opm.gov/data/) for public workforce datasets
2. **FedScope**: OPM's FedScope tool provides cube-based access to employment, accessions, separations
3. **API**: OPM provides REST APIs for some datasets (requires registration)
4. **Assessment Package**: This project uses a pre-provided assessment dataset package containing monthly files

## Data Dictionary
Key columns across datasets:
- `length_of_service_years` — Years of federal service (numeric)
- `annualized_adjusted_basic_pay` — Annualized pay adjusted for locality (numeric)
- `agency` / `agency_code` — Employing agency
- `occupation` fields — Occupational series, group, category
- `duty_station` fields — Geographic location (state, county, city, CBSA, CSA)
- `appointment_type` — Type of appointment (Accessions)
- `separation_type` — Type of separation (Separations)

See `reports/data_dictionary/comprehensive_data_dictionary.csv` for full data dictionary.

## Versioning
- Each monthly file has a version number (v1, v2, v3, v4, v5)
- Phase 1 identified authoritative version per dataset/month (typically v4 or v5)
- Cleaning pipeline uses authoritative versions only

## Licensing & Use
- OPM federal workforce data is public domain (U.S. Government work)
- No restrictions on analysis or publication of derived insights
- Attribution to OPM as source recommended