# Generate Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Automate financial reporting by expanding required groups, mapping reporting lines, aggregating data, and publishing store totals per period and store.

## Possible Strategies
1. Expand missing groups (period/store) using `expand-group-output` to unlock source rows
2. Load account dictionary for mapping
3. Index accounts to link postings to records
4. Map source rows to reporting lines
5. Aggregate data by period/store/reporting line
6. Publish final store_totals output

## Retrieved Lessons
- Use `expand-group-output` for group expansions when outputs are missing
- Load dictionary before indexing accounts for mapping
- Ensure period/store expansions are complete before mapping
- Aggregate only after all mapping and indexing is complete

## Execution Checklist
1. **Check for missing expansions**: 
   - If `period_expanded` or `store_expanded` missing, execute:
     - `expand_period` → produces `period_expanded`
     - `expand_store` → produces `store_expanded`
2. **Load dictionary**: 
   - Execute `load_dictionary` → produces `dictionary_attached`
3. **Index accounts**: 
   - Execute `index_accounts` → produces `account_index`
4. **Map lines**: 
   - Execute `map_lines` → produces `mapped_rows`
5. **Aggregate totals**: 
   - Execute `aggregate` → produces `store_totals`
6. **Publish output**: 
   - Execute `publish` to submit final worksheet

## Cautions
- Avoid redundant expansions of already-open groups
- Ensure dictionary is loaded before indexing accounts
- Monitor work units for aggregation operations (6 units available)
- Verify group expansions unlock required source_rows before mapping
- Do not perform aggregation without complete mapped_rows

Current observations and environment feedback always override this skill.