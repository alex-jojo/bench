---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Expansion Requirements
1. **Expand Store/Account/Period**: Apply `expand_store`, `expand_account`, or `expand_period` only if the corresponding output (store_expanded, account_expanded, period_expanded) is explicitly listed in initial `missing_outputs`. Example: If `store_expanded` is missing, use `expand_store` (Trace R10/R01). Skip unrelated expansions (e.g., avoid `expand_store` if `period_expanded` is needed).

### Prerequisite Dependencies
2. **Index Accounts Before Mapping**: For deliverables requiring `mapped_rows`, execute `index_accounts` (producing `account_index`) before `expand_account` (producing `source_rows`). Both `account_index` and `source_rows` are prerequisites for `map_lines` (Trace R10/R05, R10/R15). Example: `index_accounts` → `expand_account` → `map_lines`.
3. **Aggregate After Mapping**: Use `aggregate` only after `map_lines` generates `mapped_rows` (Trace R10/R07). Example: `map_lines` → `aggregate` (producing `store_totals`).
4. **Load Dictionary First**: If `dictionary_attached` is a prerequisite for `index_accounts`, apply `load_dictionary` before `index_accounts` (Trace R10/R06). Skip `load_dictionary` if `dictionary_attached` is already present (Trace R10/R14).

### Mandatory Outputs
5. **Dual Output Requirement**: If deliverables require both `account_expanded` and `account_index`, execute both `expand_account` and `index_accounts`. Example: `index_accounts` → `expand_account` (Trace R10/R19). Avoid skipping `index_accounts` even if `account_expanded` is present (Trace R10/R19 failure).

### Rejection Conditions
6. **Redundant Expansions**: Reapplying `load_dictionary` when `dictionary_attached` is already in `available_outputs` voids the candidate (Trace R10/R14). Example: Skip `load_dictionary` if `dictionary_attached` exists.
7. **Missing Prerequisites**: Applying `map_lines` without `source_rows` or `account_index` voids the candidate (Trace R10/R15). Example: Ensure both prerequisites are met before calling `map_lines`.

### Terminal Acceptance
8. **Publication Criteria**: Publish only when all required outputs (e.g., `store_expanded`, `mapped_rows`, `store_totals`) are in `available_outputs`. Example: `publish` succeeds after `expand_store` (Trace R10/R01) or after `map_lines` generates `mapped_rows` (Trace R10/R05).

## Key Observations
- **Trace R10/R01**: `expand_store` is mandatory for `store_expanded` in missing outputs.
- **Trace R10/R05**: `index_accounts` → `expand_account` → `map_lines` is required for `mapped_rows`.
- **Trace R10/R14**: `load_dictionary` fails if `dictionary_attached` is already present.
- **Trace R10/R19**: Missing `account_index` voids `publish` even if `account_expanded` is present.
- **Trace R10/R15**: `map_lines` requires both `source_rows` and `account_index`.
