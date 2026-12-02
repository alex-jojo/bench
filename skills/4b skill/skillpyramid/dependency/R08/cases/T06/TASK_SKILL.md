# Ledger Close Totals Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed store totals per period and reporting line by leveraging existing worksheet data, dictionary mappings, and aggregation tools.

## Possible Strategies
1. **Load Account Dictionary**: Attach the account dictionary to enable mapping of source rows to reporting lines.
2. **Index Accounts**: Build an account index to link source accounts to supplier records.
3. **Map Lines**: Assign reporting lines to original postings using the dictionary and index.
4. **Aggregate Totals**: Use the `aggregate` tool to produce `store_totals` by period and store.
5. **Publish**: Submit the worksheet once all deliverables are met.

## Retrieved Lessons
- **work-order-processing-workflow**: Hierarchical tool sequencing for financial worksheet processing.
- **dependency-r08-r07**: Dictionary-mapping-aggregation pipeline for store totals.

## Execution Checklist
1. **Check Dictionary Availability**: Ensure `dictionary_attached` is present (requires `load_dictionary`).
2. **Index Accounts**: Call `index_accounts` to generate `account_index` (required for mapping).
3. **Map Lines**: Use `map_lines` to produce `mapped_rows` (requires `dictionary_attached` and `account_index`).
4. **Aggregate Totals**: Apply `aggregate` to generate `store_totals` (requires `mapped_rows` and `period_expanded` from starting stock).
5. **Publish**: Confirm `store_totals` is present and call `publish` to finalize the deliverable.

## Cautions
- Missing prerequisites (e.g., `dictionary_attached`, `account_index`) invalidate operations.
- Single-use processing: Reapplying tools voids the candidate and ends the order.
- Prioritize using `period_expanded` from starting stock to avoid redundant expansions.
- If `source_rows` are unavailable, ensure `expand_store` is called before `map_lines`.