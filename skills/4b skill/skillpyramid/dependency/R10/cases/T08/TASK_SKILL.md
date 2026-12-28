# Ledger Close Store Totals Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial Ledger Processing: Generate store-level totals per period and reporting line while preserving year-end adjustment entries.

## Possible Strategies
1. **Load Dictionary**: Attach account dictionary to enable account indexing.
2. **Index Accounts**: Build batch index linking source accounts to supplier records.
3. **Map Lines**: Assign reporting lines to source rows, preserving signed amounts.
4. **Aggregate**: Generate store totals by period and store, ensuring year-end adjustments are not merged.
5. **Publish**: Submit worksheet when store_totals meet deliverable criteria.

## Retrieved Lessons
- **deliverable-materialization-pattern**: Structured workflow for tool-based deliverable generation (expand → index → map → aggregate → publish).
- **grouped-process-flow-for-deliverable-materialization**: Sequential expansion/indexing/aggregation pattern for store-level totals.
- **dependency-r10-r07**: Valid pathway of index_accounts → map_lines → aggregate → publish for store_totals.
- **dependency-r10-r06**: Necessity of dictionary_attached and account_index for map_lines to function.

## Execution Checklist
1. **Load Dictionary** (`load_dictionary`) to attach account dictionary (required for mapping).
2. **Index Accounts** (`index_accounts`) to generate account_index (required for mapping).
3. **Map Lines** (`map_lines`) to assign reporting lines to source_rows, preserving signed amounts.
4. **Aggregate** (`aggregate`) to produce store_totals by period and store, ensuring year-end adjustments are not merged.
5. **Publish** (`publish`) when store_totals and required outputs (account_index, dictionary_attached, mapped_rows) are present.

## Cautions
- **Preserve Year-End Adjustments**: Ensure mapping and aggregation do not combine entries with equal signed amounts.
- **Order Constraints**: Indexing must precede mapping, and mapping must precede aggregation.
- **Single-Use Processing**: Avoid reapplying operations already performed (e.g., `expand_store` is already expanded in starting stock).
- **Publication Criteria**: Only publish when store_totals meet the target criteria and all required outputs are materialized.

Current observations and environment feedback always override this skill.