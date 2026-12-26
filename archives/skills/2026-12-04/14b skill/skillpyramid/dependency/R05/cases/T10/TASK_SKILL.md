# Store Total Generation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals (`store_totals`) grouped by period, store, and reporting line using worksheet expansion and aggregation tools

## Possible Strategies
1. Expand store and period groups to unlock source data
2. Map source rows to reporting lines
3. Aggregate mapped data by period/store/reporting line
4. Publish final totals when deliverable is complete

## Retrieved Lessons
- From **expansion-tool-selection-and-application-for-output-materialization**: Use `expand_store` to unlock `source_rows` and `expand_period` to get period data
- From **dependency-r05-r10**: `map_lines` requires `source_rows` and must follow `expand_store`
- From **dependency-r05-r07**: `aggregate` produces `store_totals` when grouping keys (period, store, reporting line) are available

## Execution Checklist
1. **Check starting stock**: Confirm `base_worksheet`, `account_index`, and `dictionary_attached` are available
2. **Expand store group**: Use `expand_store` to unlock `source_rows` (required for mapping)
3. **Expand period group**: Use `expand_period` to ensure period data is available for grouping
4. **Map reporting lines**: Apply `map_lines` to assign reporting lines to `source_rows`, producing `mapped_rows`
5. **Aggregate data**: Use `aggregate` with grouping keys (period, store, reporting line) to produce `store_totals`
6. **Verify deliverable**: Confirm `store_totals` contains one signed total per period/store/reporting line combination
7. **Publish**: Submit via `publish` when deliverable is complete

## Cautions
- Avoid reprocessing completed steps (single-use operations void the candidate)
- Ensure sufficient work units remain (5 available) for all steps
- Verify grouping keys match delivery requirements (period, store, reporting line)
- Do not apply `expand_account` unless `account_expanded` is explicitly required
- Skip redundant expansions if grouping data is already available

Current observations and environment feedback always override this skill.