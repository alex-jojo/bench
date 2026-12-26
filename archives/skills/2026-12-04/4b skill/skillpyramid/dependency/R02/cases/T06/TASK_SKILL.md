# Process Period-Store-Reporting Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals per period and reporting line using available worksheet expansions, indexing, and aggregation tools.

## Possible Strategies
1. **Load the account dictionary** to enable mapping and indexing.
2. **Index accounts** to link source accounts to supplier records.
3. **Expand the store group** to materialize store-level data.
4. **Map lines** to assign reporting lines to postings.
5. **Aggregate totals** by period and store.
6. **Publish** the final worksheet once `store_totals` is validated.

## Retrieved Lessons
- **data-processing-and-publication-workflow**: Group expansions (e.g., `expand_store`) and tool sequences (e.g., `index_accounts` → `map_lines` → `aggregate`) are critical for structured outputs.
- **dependency-r02-r07**: `index_accounts` must precede `map_lines`, which must precede `aggregate` to produce `store_totals`.
- **dependency-r02-r05**: Pre-expanded `period_expanded` and `store_expanded` reduce redundant operations.

## Execution Checklist
1. **Load the account dictionary** (`load_dictionary`) to attach the supplier's account definitions.
2. **Index accounts** (`index_accounts`) to build the batch index for mapping.
3. **Expand the store group** (`expand_store`) to materialize store-level data (required since `store_expanded` is missing).
4. **Map lines** (`map_lines`) to assign reporting lines to postings.
5. **Aggregate totals** (`aggregate`) to produce `store_totals` grouped by period and store.
6. **Publish** (`publish`) once `store_totals` is confirmed as the deliverable.

## Cautions
- **Single-use tools**: Once applied (e.g., `expand_store`), they cannot be reapplied. Missing prerequisites (e.g., `dictionary_attached`) void the candidate.
- **Order dependency**: `index_accounts` must precede `map_lines`, which must precede `aggregate`.
- **Pre-expanded data**: `period_expanded` is already available, so `expand_period` is unnecessary.
- **Validation**: Ensure `store_totals` meets the required grouping (period, store, reporting line) before publishing.