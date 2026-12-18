# Year-End Adjustment Register Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process year-end adjustment data by expanding groups, mapping source rows to reporting lines, and aggregating totals while preserving batch integrity.

## Possible Strategies
1. Load dictionary and build account index for mapping
2. Sequentially expand period → store → account groups
3. Map source rows to reporting lines using account index
4. Aggregate totals by period, store, and reporting line
5. Publish final store_totals output

## Retrieved Lessons
- Use `load_dictionary` and `index_accounts` first to enable mapping (dependency-r02-r07)
- Expand groups in period → store → account order (sequential-account-expansion)
- Map lines requires account_index from indexing step (dependency-r02-r06)
- Aggregate mapped rows to produce store_totals (dependency-r02-r07)

## Execution Checklist
1. **Load Dictionary & Index Accounts**: 
   - Use `load_dictionary` to attach account dictionary
   - Apply `index_accounts` to create account_index
   - Verify `dictionary_attached` and `account_index` in available_outputs

2. **Expand Groups Sequentially**: 
   - Apply `expand_period` (opens outermost period group)
   - Apply `expand_store` (next store group)
   - Apply `expand_account` (final account group)
   - Confirm `period_expanded`, `store_expanded`, `account_expanded` in available_outputs

3. **Map Source Rows**: 
   - Use `map_lines` with existing `account_index`
   - Verify `mapped_rows` appears in available_outputs

4. **Aggregate Totals**: 
   - Apply `aggregate` to compute store_totals by period/store/reporting line
   - Confirm `store_totals` in available_outputs

5. **Publish Output**: 
   - Use `publish` when worksheet contains required store_totals
   - Ensure year-end adjustment batch entries remain unaltered

## Cautions
- Do not skip group expansion steps (requires period → store → account order)
- Verify all prerequisites exist before each operation
- Preserve batch separation during aggregation
- Monitor work units (4 available) and remaining calls (6 max)
- Avoid redundant operations (already applied steps void the candidate)

Current observations and environment feedback always override this skill.