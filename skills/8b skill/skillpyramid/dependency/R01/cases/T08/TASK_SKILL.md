# Generate Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals per period and reporting line while preserving year-end adjustment entries. Requires loading the account dictionary, mapping source rows to reporting lines, and aggregating totals.

## Possible Strategies
1. Load the account dictionary to enable mapping
2. Index accounts to create account_index (required for mapping)
3. Map source rows to reporting lines using expanded groups
4. Aggregate totals using store grouping keys
5. Publish the final worksheet with store_totals

## Retrieved Lessons
- **Dictionary Attachment**: `load_dictionary` is required before mapping (dependency-r01-r05)
- **Account Indexing**: `index_accounts` creates needed account_index for mapping (dependency-r01-r07)
- **Group Expansion**: Already expanded groups (account_expanded, period_expanded, store_expanded) are available from starting_stock
- **Mapping Workflow**: `map_lines` requires expanded groups and source_rows (dependency-r01-r05)
- **Aggregation**: `aggregate` produces required store_totals output (dependency-r01-r20)

## Execution Checklist
1. **Check Dictionary**: Use `inspect` to confirm `dictionary_attached` is missing (initially_missing_outputs includes it)
2. **Load Dictionary**: Execute `load_dictionary` (1 call, 1 work unit)
3. **Index Accounts**: Execute `index_accounts` (1 call, 1 work unit)
4. **Map Lines**: Execute `map_lines` (1 call, 1 work unit)
5. **Aggregate Totals**: Execute `aggregate` (1 call, 1 work unit)
6. **Verify Outputs**: Use `inspect` to confirm `store_totals` appears in available_outputs
7. **Publish**: Execute `publish` (0 work units) when worksheet meets deliverable requirements

## Cautions
- **Preserve Adjustments**: Ensure mapping doesn't alter year-end adjustment entries
- **Work Unit Limits**: 4 work units will be consumed by 4 operations (load_dictionary, index_accounts, map_lines, aggregate)
- **Call Limits**: 6 calls available - 4 will be used for processing, leaving 2 calls for verification
- **Prerequisite Order**: Dictionary must be loaded before indexing accounts
- **No Redundancy**: Already expanded groups (account_expanded, period_expanded, store_expanded) should not be re-expanded

Current observations and environment feedback always override this skill.