# Generate Store Totals with Expansions and Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` by expanding store and period groups, mapping postings to reporting lines, and aggregating using pre-attached account index and dictionary.

## Possible Strategies
1. Expand store and period groups to unlock source data structure
2. Map postings to reporting lines using pre-existing account index
3. Aggregate by period/store/reporting line combination
4. Publish when store_totals is available

## Retrieved Lessons
- "Index-Accounts-Then-Map-Then-Aggregate for Store Totals (with reuse)" provides the core mapping->aggregation sequence
- "Provisional Skill: Reuse Index, Expand Period, Map Lines, Publish" shows period expansion and mapping workflow
- "dependency-r11-r10" demonstrates the interaction between account index, period expansion, and line mapping

## Execution Checklist
1. Apply `expand_store` to unlock store group structure
2. Apply `expand_period` to finalize period group structure
3. Apply `map_lines` to assign reporting lines to postings
4. Apply `aggregate` with grouping keys (period, store, reporting line)
5. Use `publish` when store_totals is available

## Cautions
- Do not re-run index_accounts as it's already in starting_stock
- Ensure store/period expansions are done before mapping
- Verify grouping keys match target requirements (period, store, reporting line)
- Monitor work_units (max 5) and calls (max 7) to avoid resource exhaustion
- If source_rows is missing after expansions, consider alternative data unlocking methods

Current observations and environment feedback always override this skill.