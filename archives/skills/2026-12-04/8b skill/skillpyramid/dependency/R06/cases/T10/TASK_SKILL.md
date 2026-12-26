# Generate Store Totals with Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store_totals output by expanding period and store groups, mapping source data to reporting lines, and aggregating totals per period, store, and reporting line.

## Possible Strategies
1. Expand period and store groups to unlock source_rows and enable dimensional breakdown
2. Map source data to reporting lines using dictionary_attached
3. Aggregate totals using store-level grouping
4. Publish final store_totals output

## Retrieved Lessons
- **Group Expansion**: Use `expand_period` and `expand_store` to unlock source_rows (dependency-r06-r08)
- **Mapping Requirement**: `map_lines` requires source_rows and dictionary_attached (dependency-r06-r07)
- **Aggregation Sequence**: `aggregate` depends on `mapped_rows` (dependency-r06-r07)
- **Prerequisite Check**: Ensure account_index is present before mapping (dependency-r06-r19)

## Execution Checklist
1. **Verify Prerequisites**: Confirm `account_index` and `dictionary_attached` are available in `available_outputs`
2. **Expand Groups**: 
   - Apply `expand_period` to produce `period_expanded`
   - Apply `expand_store` to produce `store_expanded`
3. **Map Data**: 
   - Apply `map_lines` to produce `mapped_rows` (requires `source_rows` available after group expansions)
4. **Aggregate Totals**: 
   - Apply `aggregate` to produce `store_totals` (requires `mapped_rows`)
5. **Publish**: 
   - Apply `publish` when `store_totals` is available in `available_outputs` and all required grouping keys (period, store, reporting line) are present

## Cautions
- **Single-use Processing**: Reapplying expansion tools after outputs are available voids the candidate
- **Resource Limits**: Ensure remaining work units (5) and calls (7) are sufficient for all steps
- **Prerequisite Order**: 
  - Expand groups before mapping
  - Map before aggregation
  - Never apply aggregation without mapped_rows
- **Output Availability**: 
  - Confirm `source_rows` becomes available after group expansions
  - Verify `mapped_rows` is present before aggregation
- **Publication Timing**: Publish only when all required grouping keys (period, store, reporting line) are present in `store_totals`

Current observations and environment feedback always override this skill.