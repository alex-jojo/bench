# Store Totals Aggregation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level financial totals grouped by period and reporting line, then submit the final output for delivery.

## Possible Strategies
1. Attach the account dictionary to enable account mapping
2. Expand the store group to access source data
3. Build account indexes to link accounts to records
4. Map reporting lines to original postings
5. Aggregate totals using the mapped data
6. Publish the final worksheet with signed totals

## Retrieved Lessons
- **Dictionary Attachment**: `load_dictionary` is required before account indexing (dependency-r06-r06)
- **Group Expansion**: `expand_store` must precede mapping operations (dependency-r06-r05)
- **Prerequisite Order**: Indexing must occur before mapping, which must occur before aggregation (dependency-r06-r07)
- **Resource Management**: 7 work units are available for processing steps

## Execution Checklist
1. **Check Dictionary Status**: Use `inspect` to confirm `dictionary_attached` is available
2. **Expand Store Group**: Execute `expand_store` to produce `store_expanded` (required for mapping)
3. **Index Accounts**: Run `index_accounts` to create `account_index` (prerequisite for mapping)
4. **Map Reporting Lines**: Apply `map_lines` to generate `mapped_rows` (requires both `store_expanded` and `account_index`)
5. **Aggregate Totals**: Use `aggregate` to produce `store_totals` (requires `mapped_rows`)
6. **Publish Output**: Execute `publish` when `store_totals` is available and all prerequisites are met

## Cautions
- **Prerequisite Sensitivity**: Failure to complete steps in order will void the worksheet
- **Resource Limits**: 7 work units limit the number of processing steps that can be executed
- **Single-Use Rules**: Each tool can only be applied once per order
- **Inspection Requirement**: Always verify available outputs before proceeding with dependent operations
- **Call Limit**: 9 remaining calls allow for 5 processing steps plus inspection/publish

Current observations and environment feedback always override this skill.