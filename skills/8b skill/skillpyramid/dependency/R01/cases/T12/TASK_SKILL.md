# Year-End Adjustment Mapping Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map original postings to reporting lines using available group expansions and dictionary, ensuring batch entry integrity for year-end adjustments.

## Possible Strategies
1. Confirm dictionary attachment and account indexing completeness
2. Expand missing account and store groups
3. Execute mapping operation with validated prerequisites
4. Publish mapped_rows output

## Retrieved Lessons
- **Group Expansion Order**: Expand account groups before mapping (dependency-r01-r05)
- **Dictionary Dependency**: Ensure dictionary is attached before mapping (dependency-r01-r06)
- **Single Publish**: Finalize with one publication after mapping (dependency-r01-r10)

## Execution Checklist
1. **Verify Dictionary**: Confirm `dictionary_attached` is in `available_outputs` (already in starting_stock)
2. **Expand Account**: Use `expand_account` to generate `account_expanded` (required for mapping)
3. **Expand Store**: Use `expand_store` to generate `store_expanded` (required for full batch preservation)
4. **Map Lines**: Execute `map_lines` with dictionary and expanded groups to produce `mapped_rows`
5. **Publish**: Submit worksheet for delivery once `mapped_rows` is generated

## Cautions
- **Resource Limits**: Monitor work units (3 available) and remaining calls (5)
- **Single-Use Operations**: Avoid repeating expansions or mappings
- **Batch Preservation**: Do not apply aggregations that merge batch entries
- **Prerequisite Checks**: Ensure `account_expanded` and `store_expanded` are available before mapping

Current observations and environment feedback always override this skill.