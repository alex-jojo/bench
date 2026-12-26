# Store Totals Sequential Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store_totals by sequentially processing dictionary attachment, period expansion, account indexing, line mapping, and aggregation to meet the requirement of delivering signed totals per period, store, and reporting line.

## Possible Strategies
1. Attach the account dictionary (`load_dictionary`) to enable line mapping
2. Expand the period group (`expand_period`) to unlock period-level data
3. Build the account index (`index_accounts`) using expanded groups
4. Map reporting lines to original postings (`map_lines`) with dictionary and index
5. Aggregate totals (`aggregate`) by period/store/reporting line
6. Publish when store_totals is available

## Retrieved Lessons
- **load_dictionary** is critical for mapping (dependency-r12-r07)
- **expand_period** enables account indexing (dependency-r12-r09)
- **index_accounts** requires period expansion (dependency-r12-r09)
- **map_lines** depends on both dictionary and index (dependency-r12-r05)
- **aggregate** produces store_totals directly (dependency-r12-r07)

## Execution Checklist
1. **Check dictionary status**: If `dictionary_attached` is missing, use `load_dictionary` (1 call, 1 work unit)
2. **Expand period group**: Use `expand_period` to generate `period_expanded` (2nd call, 1 work unit)
3. **Build account index**: Apply `index_accounts` after period expansion (3rd call, 1 work unit)
4. **Map reporting lines**: Use `map_lines` with dictionary and index (4th call, 1 work unit)
5. **Aggregate totals**: Execute `aggregate` to produce `store_totals` (5th call, 1 work unit)
6. **Publish results**: Use `publish` when `store_totals` is available (6th call, 0 work units)

## Cautions
- Missing `dictionary_attached` blocks line mapping
- Period expansion is prerequisite for account indexing
- Work units limit sequential processing (max 6 units available)
- Publish only when `store_totals` is in available_outputs
- Order matters: expand_period → index_accounts → map_lines → aggregate

Current observations and environment feedback always override this skill.