# Generate Store Totals with Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals by aggregating mapped data after loading the account dictionary, expanding period and store groups, and mapping reporting lines.

## Possible Strategies
1. Load the account dictionary to enable mapping and expansion
2. Expand period and store groups to unlock grouping keys
3. Map reporting lines to postings using dictionary linkage
4. Aggregate totals by period/store using mapped data
5. Publish the final store totals

## Retrieved Lessons
- **load-dictionary** is mandatory for all downstream operations (from dependency-r05-r07 and expand-groups-for-source-rows)
- **expand_period** and **expand_store** must precede mapping (from dependency-r05-r13)
- **map_lines** requires dictionary attachment (from dependency-r05-r17)
- **aggregate** produces the required store_totals output (from dependency-r05-r07)

## Execution Checklist
1. **Check dictionary status**: Use `inspect` to confirm `dictionary_attached` is in `available_outputs`  
   - If missing, execute `load_dictionary` (costs 1 call, 1 work unit)
2. **Expand period group**: Execute `expand_period` (produces `period_expanded`)  
   - Verify `period_expanded` appears in `available_outputs` via `inspect`
3. **Expand store group**: Execute `expand_store` (produces `store_expanded`)  
   - Confirm `store_expanded` is present before mapping
4. **Map reporting lines**: Execute `map_lines` (produces `mapped_rows`)  
   - Validate `mapped_rows` appears in `available_outputs` via `inspect`
5. **Aggregate totals**: Execute `aggregate` (produces `store_totals`)  
   - Ensure `mapped_rows` is available before aggregation
6. **Publish results**: Execute `publish` when `store_totals` is in `available_outputs`  
   - Confirm publication succeeds with remaining calls > 0

## Cautions
- **Critical dependency**: Dictionary attachment is required for all operations; failure to load it voids the candidate
- **Group expansion order**: Period and store expansions must occur before mapping
- **Work unit limits**: Max 6 work units available (1 for load_dictionary, 1 for each expansion, 1 for map_lines, 1 for aggregate, 1 for publish)
- **Call limits**: Max 8 calls available (1 for load_dictionary, 1 for each expansion, 1 for map_lines, 1 for aggregate, 1 for publish, 1 for inspect if needed)
- **Prerequisite checks**: Always verify outputs exist via `inspect` before proceeding to next step

Current observations and environment feedback always override this skill.