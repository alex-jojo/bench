

```markdown
# Skill: Work Order Execution for Deliverable Publication

## Application Procedure
1. **Inspect** the worksheet to confirm available outputs and required deliverables.
2. **Check for required outputs** (e.g., `account_expanded`, `period_expanded`, `store_expanded`, `dictionary_attached`, `mapped_rows`, `store_totals`, `source_rows`) based on the deliverable.
3. **If the required output is missing**, perform the necessary expansion or processing:
   - **Expand account group** (`expand_account`) if `account_expanded` is required.
   - **Expand period group** (`expand_period`) if `period_expanded` is required.
   - **Expand store group** (`expand_store`) if `store_expanded` is required.
   - **Load dictionary** (`load_dictionary`) if `dictionary_attached` is required.
   - **Index accounts** (`index_accounts`) if `account_index` is required for dictionary mapping.
   - **Map lines** (`map_lines`) if `mapped_rows` is required.
   - **Aggregate** (`aggregate`) if `store_totals` is required.
4. **Publish** the worksheet when all required outputs are present and the deliverable is met.

## Conditional Rules
- **Expand Group**: If the required output (e.g., `account_expanded`) is missing, expand the corresponding group. If expansion fails (e.g., due to unmet prerequisites), the candidate is voided.
- **Load Dictionary**: If `dictionary_attached` is required, load the dictionary after `account_index` is generated (via `index_accounts`).
- **Map Lines**: If `mapped_rows` is required, ensure `dictionary_attached` and `store_expanded` are present. If `expand_period` is not explicitly called, `map_lines` may fail.
- **Aggregate**: If `store_totals` is required, ensure `dictionary_attached` and `mapped_rows` are present. If `store_expanded` is not explicitly generated, aggregation may fail.
- **Publish**: Only valid if all required outputs (e.g., `store_expanded`, `mapped_rows`, `store_totals`, `source_rows`) are present. If any required output is missing, publication is rejected.

## Resolved Cases
- **Expand Account/Period/Store**: Required for `account_expanded`, `period_expanded`, `store_expanded` respectively. Failure to expand voids the candidate.
- **Load Dictionary**: Required before `map_lines`. Must follow `index_accounts` to avoid failure.
- **Map Lines**: Requires `dictionary_attached` and `store_expanded`. Explicit `expand_period` is mandatory for success.
- **Aggregate**: Requires `dictionary_attached` and `mapped_rows`. `store_expanded` is not sufficient.
- **Publish**: Valid only when all required outputs are explicitly generated (e.g., `store_expanded`, `mapped_rows`, `store_totals`, `source_rows`).

## Unresolved Cases
- **Alternative Paths**: Whether `expand_account` or `expand_period` can be skipped if `store_expanded` is already present. Evidence does not resolve this.
- **Dictionary Mapping**: Whether `account_index` is strictly required for `load_dictionary` or if `source_rows` could suffice.
- **Store Expansion**: Whether `store_expanded` can be generated without `expand_store` if `period_expanded` is already present.
- **Mapping Conflicts**: Whether `map_lines` can succeed without `expand_period` if `period_expanded` is in starting_stock.
- **Aggregate vs. Store Totals**: Whether `aggregate` can replace `store_expanded` for `store_totals` in some cases.

## Exceptions
- **Failed Expansion**: If `expand_account`, `expand_period`, or `expand_store` fails (e.g., due to unmet prerequisites), the candidate is voided, and the work order ends.
- **Missing Dictionary**: If `dictionary_attached` is missing, publication is rejected even if other outputs are present.
- **Unmet Prerequisites**: If `index_accounts` is applied without `account_expanded`, the candidate is voided.
- **Incorrect Tool Use**: Using `aggregate` for `mapped_rows` or `map_lines` for `store_totals` results in failure.

## Notes
- **Single-Use Processing**: Tools like `expand_account`, `load_dictionary`, and `map_lines` can only be applied once. Reusing them voids the candidate.
- **Resource Constraints**: If work units are exhausted, processing attempts have no effect on the worksheet.
- **Publication**: Only valid when the worksheet meets the deliverable criteria (e.g., `store_expanded`, `mapped_rows`, `store_totals`, `source_rows`).

This skill synthesizes the tested cases and resolves conflicts based on the observed dependencies, ensuring minimal calls and correct output generation for publication.
```