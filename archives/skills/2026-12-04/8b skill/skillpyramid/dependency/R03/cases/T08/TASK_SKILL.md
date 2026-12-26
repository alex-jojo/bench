# Generate Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `store_totals` deliverable by sequencing index_accounts, load_dictionary, map_lines, and aggregate operations while preserving year-end adjustment entries.

## Possible Strategies
1. Attach account dictionary using `load_dictionary` (required for mapping)
2. Create `account_index` via `index_accounts` to link source accounts to supplier records
3. Map source_rows to reporting lines using `map_lines` with existing expanded groups
4. Aggregate mapped_rows into store_totals using `aggregate` for period/store/reporting line totals
5. Publish final output once validation confirms signed totals per grouping

## Retrieved Lessons
- **dependency-r03-r07**: Confirms store_totals requires expand-account (already available in starting_stock) and sequential processing
- **dependency-r03-r10**: Emphasizes mapping prerequisites (account expansion/indexing/period expansion) must be completed before map_lines
- **dependency-r03-r08**: Validates expansion sequence for source_rows availability (already satisfied via starting_stock)

## Execution Checklist
- [ ] **Verify** `dictionary_attached` is missing (initially_missing_outputs includes it)
- [ ] **Apply** `load_dictionary` to attach account dictionary (produces `dictionary_attached`)
- [ ] **Check** `account_index` is missing (initially_missing_outputs includes it)
- [ ] **Apply** `index_accounts` to create `account_index` (links source accounts to supplier records)
- [ ] **Check** `mapped_rows` is missing (initially_missing_outputs includes it)
- [ ] **Apply** `map_lines` to assign reporting lines to source postings
- [ ] **Check** `store_totals` is missing (initially_missing_outputs includes it)
- [ ] **Apply** `aggregate` to produce `store_totals` with grouping keys (period, store, reporting line)
- [ ] **Validate** signed totals preservation for year-end adjustments
- [ ] **Publish** when worksheet meets deliverable requirements

## Cautions
- Ensure `dictionary_attached` is created before mapping (missing in starting_stock)
- Avoid redundant operations - `account_expanded`, `period_expanded`, `store_expanded` are already available
- Confirm `mapped_rows` is generated before aggregation
- Preserve year-end adjustment entries by not modifying existing expanded groups
- Monitor work_units (4 available) and remaining_calls (6) to optimize processing sequence