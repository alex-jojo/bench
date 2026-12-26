# Store Total Aggregation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` by unlocking nested data groups, mapping source rows to reporting lines, and aggregating by period-store-reporting-line.

## Possible Strategies
Follow the group-expansion sequence (store → account → period) to unlock data, then map lines using available index and dictionary, and finally aggregate.

## Retrieved Lessons
- **group-expansion-sequence-for-data-unlocking**: Sequential group expansion (store → account → period) is critical to unlock nested data.
- **dependency-r04-r10**: Mapping requires prior expansions (`expand_account`, `expand_period`) and dictionary attachment (already present in starting_stock).
- **dependency-r04-r20**: Expanding period unlocks `source_rows`, which is prerequisite for mapping.

## Execution Checklist
1. **Expand groups** in order: 
   - `expand_store` (if `store_expanded` is missing)
   - `expand_account` (if `account_expanded` is missing)
   - `expand_period` (to unlock `source_rows`)
2. **Map lines** using `map_lines` (requires `source_rows`, `account_index`, and `dictionary_attached` all present)
3. **Aggregate** using `aggregate` to produce `store_totals` (requires `mapped_rows`)
4. **Publish** when `store_totals` is available in `available_outputs`

## Cautions
- Group expansions must follow store → account → period order to avoid voiding the candidate.
- `map_lines` requires `source_rows` (unlocked by `expand_period`) and `dictionary_attached` (already present).
- Aggregation consumes work units; ensure sufficient resources remain before calling `aggregate`.
- If `source_rows` is not available after expanding period, check for missing prerequisites like `account_index` or `dictionary_attached`.

Current observations and environment feedback always override this skill.