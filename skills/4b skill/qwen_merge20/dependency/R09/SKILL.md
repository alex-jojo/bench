

```markdown
# Skill: Work Order Processing with Required Outputs

## Application Procedure
1. **Inspect** the worksheet to confirm available outputs and remaining resources.
2. **Check for required outputs** (`store_expanded`, `period_expanded`, `account_expanded`, `dictionary_attached`, `mapped_rows`). If missing, apply necessary tools in order of dependency.
3. **Apply tools** to generate missing outputs:
   - If `dictionary_attached` is missing, **load_dictionary**.
   - If `account_expanded` is missing, **expand_account**.
   - If `store_expanded` is missing, **expand_store**.
   - If `period_expanded` is missing, **expand_period**.
   - If `mapped_rows` is missing, **map_lines** after `dictionary_attached` and `account_expanded`.
4. **Publish** when all required outputs are present and the worksheet meets the deliverable criteria.

## Conditional Rules
- **`load_dictionary`**: Required to attach the account dictionary. If missing, apply it before `map_lines` or `index_accounts`.
- **`expand_account`**: Required to generate `account_expanded`, which is mandatory for publication. If missing, apply it before `index_accounts` or `map_lines`.
- **`expand_store`**: Required to generate `store_expanded`, which is necessary for publication. If missing, apply it before `expand_period` or `publish`.
- **`expand_period`**: Required to generate `period_expanded`, which is mandatory for publication. If missing, apply it before `publish`.
- **`map_lines`**: Required to generate `mapped_rows`, which is needed for deliverables involving reporting lines. Must be applied after `load_dictionary` and `expand_account`.
- **`index_accounts`**: Required to generate `account_index` if `map_lines` depends on it. Must be applied after `expand_account`.
- **`aggregate`**: Required to generate `store_totals` for deliverables involving aggregation. Must be applied after `map_lines` or `expand_store`.

## Resolved Cases
- **`store_expanded`** is critical for publication and must be generated via `expand_store` if missing.
- **`dictionary_attached`** is mandatory for `map_lines` and `index_accounts`; its absence voids the candidate.
- **`account_expanded`** is required for `index_accounts` and `map_lines`; its absence voids the candidate.
- **`period_expanded`** is required for publication and must be generated via `expand_period` if missing.
- **`mapped_rows`** is required for deliverables involving reporting lines and must be generated via `map_lines` after `load_dictionary` and `expand_account`.

## Unresolved Cases
- Whether **`expand_account`** can be skipped if `account_index` is already populated (e.g., from `load_dictionary`) remains untested.
- Whether **`expand_period`** or **`expand_store`** can be skipped if `period_expanded` or `store_expanded` are derived from `source_rows` without explicit expansion.
- Whether **`aggregate`** can be used to generate `store_totals` for deliverables that do not require `mapped_rows`.

## Notes
- **Irreversible failures** (e.g., `candidate_void`) occur if a required tool is applied without prerequisites (e.g., `map_lines` without `dictionary_attached`).
- **Single-use processing** applies to all tools; reusing an already applied operation voids the candidate.
- **Publication** is valid only when all required outputs are present and the worksheet meets the deliverable criteria.
```