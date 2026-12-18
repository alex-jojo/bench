# Reporting-Line Assignment via Dictionary and Indexing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the dictionary and account index, ensuring year-end adjustment batch entries are preserved as separate entries with equal signed amounts.

## Possible Strategies
1. Confirm `store_expanded` is available by expanding the store group if missing
2. Use existing `account_index` and `dictionary_attached` to map lines
3. Generate `mapped_rows` through `map_lines`
4. Publish when `mapped_rows` meets preservation requirements

## Retrieved Lessons
- **Expanded Store Requirement**: `store_expanded` is necessary to access source rows (dependency-r06-r05). Since `store_expanded` is initially missing, `expand_store` must be executed first.
- **Prerequisite Validation**: `map_lines` requires both `account_index` (already in starting_stock) and `store_expanded` (must be created). 
- **Preservation Rule**: The year-end adjustment batch's separate entries must remain unaltered, so aggregation (`aggregate`) is explicitly avoided.

## Execution Checklist
- **Check store_expanded availability**: If missing, execute `expand_store` (costs 1 call, 1 work unit)
- **Verify dictionary_attached**: Already present in starting_stock
- **Confirm account_index availability**: Already present in starting_stock
- **Execute map_lines**: Assign reporting lines using existing index and expanded store (costs 1 call, 1 work unit)
- **Publish**: Submit worksheet with `mapped_rows` once complete (costs 0 work units)

## Cautions
- **Store Expansion**: Always expand store before mapping to ensure source rows are accessible
- **No Aggregation**: Avoid using `aggregate` to preserve individual batch entries
- **Call Limits**: 5 calls remain; prioritize essential steps (expand_store, map_lines, publish)
- **Work Units**: 3 units available; ensure critical operations (expand_store, map_lines) are executed before resource exhaustion

Current observations and environment feedback always override this skill.