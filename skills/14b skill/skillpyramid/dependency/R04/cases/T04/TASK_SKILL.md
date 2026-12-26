# Data Aggregation with Group Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data aggregation with dependencies: produce store_totals by expanding groups, mapping lines, and aggregating with minimal calls.

## Possible Strategies
Follow a structured group expansion sequence (store → account → period) to unlock data, then load the account dictionary, index accounts, map lines to reporting categories, and finally aggregate to produce store_totals.

## Retrieved Lessons
- **group-expansion-sequence-for-data-unlocking**: Sequential group expansion (store → account → period) unlocks prerequisites for mapping and aggregation.
- **dependency-r04-r20**: Minimal steps to unlock required output by expanding period to access source_rows if needed.
- **dependency-r04-r01**: Store expansion is foundational for accessing nested data structures.

## Execution Checklist
1. **Expand Store Group**: Use `expand_store` to unlock nested store data. This is foundational for accessing account and period groups.
2. **Expand Account Group**: Use `expand_account` to access account-specific data. This step may be required to prepare for mapping or indexing.
3. **Expand Period Group**: Use `expand_period` to unlock period-based categorization. This may be necessary to access `source_rows` if missing.
4. **Load Account Dictionary**: Use `load_dictionary` to attach the account dictionary to the workbook, enabling accurate mapping.
5. **Index Accounts**: Use `index_accounts` to link source accounts to supplier record keys, if required by the deliverable.
6. **Map Lines**: Use `map_lines` to assign reporting lines to original postings. This produces `mapped_rows`, a prerequisite for aggregation.
7. **Aggregate**: Use `aggregate` to produce `store_totals` by grouping on period, store, and reporting line.
8. **Publish**: Submit the worksheet using `publish` only after `store_totals` is available in `available_outputs`.

## Cautions
- **Single-use operations**: Reusing any tool (e.g., `expand_store` again) voids the candidate and ends the order.
- **Work unit limits**: Only 7 work units are available. Prioritize steps that directly contribute to the deliverable (`store_totals`).
- **Expansion order**: Follow store → account → period to avoid voiding data access. Deviating may prevent unlocking required outputs.
- **Dictionary prerequisite**: `load_dictionary` must precede `map_lines` or `index_accounts` to ensure valid reference keys.
- **Publication validation**: Confirm `store_totals` is present in `available_outputs` before publishing to avoid failed submissions.

Current observations and environment feedback always override this skill.