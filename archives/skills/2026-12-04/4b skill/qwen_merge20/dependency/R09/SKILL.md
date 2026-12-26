

```markdown
# Skill: Work Order Processing with Conditional Tool Application

## Application Procedure
1. **Inspect** the worksheet to confirm available outputs and required deliverables.
2. **Determine the target output** (e.g., `store_expanded`, `period_expanded`, `account_expanded`, `dictionary_attached`, `mapped_rows`, `store_totals`).
3. **Apply tools in sequence** based on the target output and dependencies:
   - For `store_expanded`: Use `expand_store` directly.
   - For `period_expanded`: Use `expand_period` directly.
   - For `account_expanded`: Expand `store`, `period`, and `account` in sequence.
   - For `dictionary_attached`: Use `load_dictionary` after ensuring `account_expanded` and `period_expanded` are present.
   - For `mapped_rows`: Apply `load_dictionary`, `expand_account`, and `map_lines` in order.
   - For `store_totals`: Use `aggregate` after `map_lines` generates `mapped_rows`.
4. **Publish** when the worksheet meets the deliverable criteria, ensuring all required outputs are present.
5. **Handle exceptions**:
   - If `dictionary_attached` is missing, publication fails.
   - If `source_rows` is absent, `map_lines` fails.
   - If `account_expanded` is missing, publication fails.

## Conditional Rules
- **`expand_store`**: Directly produces `store_expanded` if the store group is exposed. Required for deliverables targeting `store_expanded`.
- **`expand_period`**: Directly produces `period_expanded` if the period group is exposed. Required for deliverables targeting `period_expanded`.
- **`expand_account`**: Required to unlock `account_expanded` for deliverables targeting `account_expanded` or `account_index`.
- **`load_dictionary`**: Mandatory for deliverables requiring `dictionary_attached` (e.g., `mapped_rows`, `account_index`). Must be applied before `map_lines` or `index_accounts`.
- **`map_lines`**: Requires `source_rows` and `dictionary_attached`. Fails if `source_rows` is missing.
- **`aggregate`**: Requires `mapped_rows` to produce `store_totals`. Fails if `mapped_rows` is not present.
- **`index_accounts`**: Requires `account_expanded` and `period_expanded` to produce `account_index`.
- **`publish`**: Valid only when the worksheet meets the deliverable criteria (e.g., `store_expanded`, `period_expanded`, `account_expanded`, `dictionary_attached`, `mapped_rows`, `store_totals`).

## Resolved Cases
- **`store_expanded`**: Achieved via `expand_store` alone.
- **`period_expanded`**: Achieved via `expand_period` alone.
- **`account_expanded`**: Achieved via sequential `expand_store`, `expand_period`, `expand_account`.
- **`dictionary_attached`**: Achieved via `load_dictionary` after `account_expanded` and `period_expanded`.
- **`mapped_rows`**: Achieved via `load_dictionary`, `expand_account`, and `map_lines`.
- **`store_totals`**: Achieved via `aggregate` after `map_lines`.

## Unresolved Cases
- **`source_rows`**: If missing, `map_lines` fails. No alternative pathway to generate `source_rows` is confirmed.
- **`account_index`**: Can be generated via `index_accounts` after `account_expanded` and `period_expanded`, but no alternative methods are verified.
- **`store_totals` without `mapped_rows`**: No valid pathway exists, as `aggregate` requires `mapped_rows`.
- **`expand_account` without `dictionary_attached`**: Fails irreversibly (e.g., in R13).
- **`map_lines` without `source_rows`**: Fails irreversibly (e.g., in R15).

## Notes
- **Single-use processing**: Applying a tool already used voids the candidate. Ensure tools are applied only once.
- **Work unit constraints**: Use work units efficiently; failed attempts consume units without altering the worksheet.
- **Publication**: Ends the order immediately upon successful publication.
```