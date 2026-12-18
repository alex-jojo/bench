# Map Lines, Aggregate, and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` by mapping source data to reporting lines and aggregating by period/store, leveraging group expansions and reusable operations.

## Possible Strategies
1. Load the account dictionary for accurate mapping
2. Index accounts to link source data to supplier keys
3. Expand period group to enable period-based aggregation
4. Map lines to reporting structures using indexed accounts
5. Aggregate mapped data into store totals by period/store
6. Publish final signed totals when all requirements are met

## Retrieved Lessons
- **Dictionary Attachment**: Always verify `dictionary_attached` exists before mapping (from `load_dictionary`)
- **Single Expansion Principle**: Use `expand_period` exclusively for period grouping (from `expand-group-and-publish`)
- **Prerequisite Ordering**: Index accounts before mapping, expand groups before aggregation (from `map-lines-and-aggregate`)

## Execution Checklist
- **Check Dictionary**: Confirm `dictionary_attached` exists via `inspect`  
- **Index Accounts**: If missing, execute `index_accounts` to create `account_index`  
- **Expand Period**: Use `expand_period` to generate `period_expanded`  
- **Map Lines**: Apply `map_lines` with `account_index` and `period_expanded` to create `mapped_rows`  
- **Aggregate Totals**: Use `aggregate` with `mapped_rows` to produce `store_totals`  
- **Final Validation**: Inspect `available_outputs` to confirm `store_totals` exists  
- **Publish**: Execute `publish` when all requirements are satisfied  

## Cautions
- **No Parallel Expansions**: Only expand one group at a time (period in this case)  
- **Prerequisite Sensitivity**: Missing `dictionary_attached` or `account_index` voids the candidate  
- **Single Submission**: `publish` ends the order immediately - no retries allowed  
- **Resource Limits**: Monitor remaining calls (8) and work units (6) throughout execution  

Current observations and environment feedback always override this skill.