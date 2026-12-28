# Ledger Close: Period-Store Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform financial reporting by aggregating store-level data into totals per period and reporting line, ensuring compliance with the target of "Deliver one signed total per period, store and reporting line."

## Possible Strategies
1. **Expand Groups**: Apply `expand_store` and `expand_period` to materialize store and period group outputs.
2. **Load Dictionary**: Attach the account dictionary to enable mapping and aggregation.
3. **Map Lines**: Assign reporting lines to source accounts using the loaded dictionary.
4. **Aggregate Totals**: Use `aggregate` to produce `store_totals` grouped by period and reporting line.
5. **Publish**: Submit the worksheet for delivery once all required outputs are materialized.

## Retrieved Lessons
- **Group Expansion Sequence**: Expand store → period groups first to generate required expanded outputs (group-expansion-for-publication).
- **Data Flow Ordering**: Load the dictionary and map lines before aggregation (publication-pipeline-coordination).
- **Resource Management**: Ensure work units are available for each step and avoid reapplying single-use operations (publication-preparation-framework).

## Execution Checklist
1. **Check for store_expanded**: If missing, apply `expand_store`.
2. **Check for period_expanded**: If missing, apply `expand_period`.
3. **Check for dictionary_attached**: If missing, apply `load_dictionary`.
4. **Check for account_index**: If missing, apply `index_accounts`.
5. **Check for mapped_rows**: If missing, apply `map_lines`.
6. **Check for store_totals**: If missing, apply `aggregate`.
7. **Publish**: Once `store_totals` is present, apply `publish`.

## Cautions
- **Order Dependency**: Store and period expansions must precede mapping and aggregation.
- **Single-Use Operations**: Do not reapply `index_accounts` or `aggregate` after failure.
- **Work Unit Constraints**: Monitor remaining work units to avoid exceeding limits.
- **Missing Prerequisites**: Skipping `index_accounts` or `load_dictionary` voids the candidate.

Current observations and environment feedback always override this skill.