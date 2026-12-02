

```markdown
# Unified Skill: Task Execution for Financial Worksheet Processing

## Application Procedure
1. **Identify Deliverable**: Determine the target output from the work order (e.g., `period_expanded`, `store_expanded`, `account_expanded`, `account_index`, `mapped_rows`, `store_totals`, `source_rows`, `dictionary_attached`).
2. **Check Starting Stock**: Use `inspect` to verify available outputs (e.g., `base_worksheet`, `dictionary_attached`, `source_rows`).
3. **Apply Conditional Rules**:
   - If deliverable is a **group expansion** (e.g., `period_expanded`, `store_expanded`, `account_expanded`), expand the corresponding group directly.
   - If deliverable is **`account_index`**, execute `load_dictionary` → `index_accounts`.
   - If deliverable is **`mapped_rows`**, execute `index_accounts` → `expand_account` → `map_lines`.
   - If deliverable is **`store_totals`**, execute `index_accounts` → `map_lines` → `aggregate`.
   - If deliverable is **`source_rows`**, expand `period`, `store`, and `account` groups if not already present.
   - If deliverable is **`dictionary_attached`**, execute `load_dictionary`.
4. **Publish**: Once all required outputs are available, call `publish`.

## Conditional Rules
- **Group Expansion**:
  - `expand_period` → `period_expanded` (if deliverable is `period_expanded`).
  - `expand_store` → `store_expanded` (if deliverable is `store_expanded`).
  - `expand_account` → `account_expanded` (if deliverable is `account_expanded`).
- **Account Index**:
  - `load_dictionary` (required if `dictionary_attached` is not in `starting_stock`).
  - `index_accounts` (requires `dictionary_attached`).
- **Mapped Rows**:
  - `index_accounts` (requires `dictionary_attached`).
  - `expand_account` (required for `map_lines`).
  - `map_lines` (requires `source_rows` and `account_index`).
- **Store Totals**:
  - `index_accounts` → `map_lines` → `aggregate` (requires `source_rows` and `account_index`).
- **Source Rows**:
  - Expand `period`, `store`, and `account` groups if not already present.
- **Dictionary Attachment**:
  - `load_dictionary` (only if `dictionary_attached` is missing from `starting_stock`).

## Unresolved Cases
1. **Group Expansion Dependencies**:
   - Expanding `store_expanded` may require prior expansions of `account_expanded` or `period_expanded` (e.g., R11).
   - `expand_account` may void the candidate if `account_index` or `mapped_rows` are missing (R13).
2. **Prerequisite Conflicts**:
   - `map_lines` requires `source_rows` and `account_index` (R15, R16).
   - `index_accounts` requires `dictionary_attached` (R12, R16).
3. **Redundant Operations**:
   - `load_dictionary` is unnecessary if `dictionary_attached` is already in `starting_stock` (R14).
   - `expand_period`/`expand_store` may be optional for `source_rows` if the base worksheet includes them (R08).
4. **Publication Timing**:
   - `publish` must occur only after all required outputs (e.g., `store_totals`, `mapped_rows`) are available (R17, R20).
5. **Tool Order Ambiguity**:
   - The sequence of `expand_*` operations may vary depending on deliverable requirements (R05, R10).
   - `aggregate` is only valid for `store_totals`, not for `mapped_rows` (R17).

## Notes
- **Single-Use Constraints**: Reusing an already executed tool voids the candidate (e.g., `expand_period` cannot be reapplied).
- **Resource Limits**: Failed submissions do not affect other cases; only the observed instance is invalidated.
- **Generalization Limitation**: This skill is context-specific to the given benchmark instance and cannot be universally applied without further testing.
```