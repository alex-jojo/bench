# Ledger Close Workflow for Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store_totals output with period-store-reporting line dimensional structure by expanding groups, mapping account lines, and aggregating totals.

## Possible Strategies
1. Load account dictionary for mapping (load_dictionary)
2. Expand period group (expand_period) as outermost group
3. Expand store group (expand_store) after period expansion
4. Index source accounts (index_accounts) for mapping
5. Map postings to reporting lines (map_lines) using dictionary and indexes
6. Aggregate totals by period/store/reporting line (aggregate)
7. Publish final store_totals output

## Retrieved Lessons
- **Period Expansion Prerequisites**: Must expand period group first (dependency-r09-r11) as outermost group
- **Reporting-Line Mapping**: Requires dictionary attachment and account indexing (dependency-r09-r05)
- **Store Totals Sequencing**: Needs expanded groups, mapping, and aggregation (dependency-r09-r07)

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach account dictionary (required for mapping)
   - Verify `dictionary_attached` appears in `available_outputs`

2. **Expand Period Group**: Apply `expand_period` to open period group
   - Confirm period group is outermost remaining group
   - Check `period_expanded` in `available_outputs`

3. **Expand Store Group**: Use `expand_store` after period expansion
   - Ensure store group is outermost remaining group
   - Verify `store_expanded` appears in `available_outputs`

4. **Index Accounts**: Execute `index_accounts` to build account index
   - Confirm `account_index` is available in `available_outputs`

5. **Map Lines**: Apply `map_lines` with dictionary and index
   - Check `mapped_rows` appears in `available_outputs`
   - Ensure no missing prerequisites (dictionary, index)

6. **Aggregate Totals**: Use `aggregate` to produce `store_totals`
   - Verify grouping keys include period, store, and reporting line
   - Confirm `store_totals` appears in `available_outputs`

7. **Publish Output**: Use `publish` when worksheet meets deliverable requirements
   - Ensure all required outputs (store_totals) are present
   - Check work units remain sufficient for publication

## Cautions
- Group expansions must occur before mapping operations
- Aggregation requires complete `mapped_rows` output
- Work units limit operation sequence (7 units available)
- Publication requires valid `store_totals` with correct dimensions
- Single-use operations: Reapplying any tool voids the candidate
- Period/store expansions must be outermost groups
- Missing prerequisites (dictionary, index) invalidate mapping
- Inspect `available_outputs` after each operation to confirm success