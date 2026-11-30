# Unresolved / Ambiguous Field Definitions Report

Generated: 2026-11-28 01:41:43

## Inferred Definitions (3 columns)
These columns lack official OPM documentation. Definitions are inferred from naming patterns.


### INFERRED_UNCERTAIN (3 columns)
- **source_file** (Employment): No official OPM definition found; inferred from column name: source_file
- **source_file** (Accessions): No official OPM definition found; inferred from column name: source_file
- **source_file** (Separations): No official OPM definition found; inferred from column name: source_file

## Cross-Dataset Definition Differences
Columns where meaning may differ across datasets:

### annualized_adjusted_basic_pay
- **Employment**: Employment: BIGINT (dollars); Accessions: DOUBLE; Separations: BIGINT
- **Accessions**: Accessions: DOUBLE type (allows decimals); Employment/Separations use BIGINT
- **Separations**: Separations: BIGINT (dollars)

### occupational_category
- **Employment**: Employment/Accessions: Near 0% null; Separations: 13.6% null, 39.4% for _code
- **Accessions**: Accessions: Near 0% null
- **Separations**: Separations: 13.6% null - higher missingness than Employment/Accessions

### occupational_category_code
- **Employment**: No specific notes
- **Accessions**: No specific notes
- **Separations**: Separations: 39.4% null - significantly higher than Employment (0.06%) and Accessions (0.11%)

### pay_basis
- **Employment**: Employment/Accessions: Near 0% null; Separations: 2.8% null (pay_basis), 4.0% null (pay_basis_code)
- **Accessions**: Accessions: Near 0% null
- **Separations**: Separations: 2.8% null - higher than Employment/Accessions

### pay_basis_code
- **Employment**: No specific notes
- **Accessions**: No specific notes
- **Separations**: Separations: 4.0% null

### appointment_not_to_exceed_date
- **Accessions**: Accessions & Separations: NTE date for temporary/term appointments
- **Separations**: No specific notes

### pathways_group
- **Accessions**: Accessions & Separations: Pathways program participation
- **Separations**: No specific notes