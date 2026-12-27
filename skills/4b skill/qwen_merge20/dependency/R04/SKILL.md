

```markdown
# Skill: Work Order Processing for Deliverable Requirements

## Application Procedure
To complete the work order, follow these steps based on the required deliverable:
1. **Check Available Outputs**: Start with the `base_worksheet` and `starting_stock` outputs.
2. **Determine Required Output**: Identify the target deliverable (e.g., `store_expanded`, `dictionary_attached`, `mapped_rows`, `store_totals`, `source_rows`, etc.).
3. **Apply Necessary Tools**: Use the minimal set of tools to generate the required output, respecting single-use constraints and dependencies.
4. **Publish**: Once the required output is present, call `publish` to finalize the order.

---

## Conditional Rules

### 1. **Dictionary Attached (`dictionary_attached`)**  
- **Required**: If the deliverable depends on `dictionary_attached` (e.g., mapping lines, store totals), and it is **not** present in `starting_stock`, call `load_dictionary`.
- **Failure**: If `load_dictionary` fails (e.g., due to missing dictionary data), the task fails. This is **not** due to invalid tool use but a system-level issue.
- **Exception**: If `dictionary_attached` is already present in `starting_stock`, skip `load_dictionary`.

### 2. **Expanded Groups (`store_expanded`, `account_expanded`, `period_expanded`)**  
- **Required**: If the deliverable requires these outputs (e.g., "Deliver one original posting per row..."), expand the corresponding group:
  - `expand_store` for `store_expanded`
  - `expand_account` for `account_expanded`
  - `expand_period` for `period_expanded`
- **Order**: If multiple expansions are needed, `expand_store` must precede `expand_account` (R02), and `expand_period` must follow `expand_store` (R03, R08).
- **Failure**: If `expand_period` is applied without `period_expanded` (e.g., missing data), it voids the candidate (R13).

### 3. **Mapping Lines (`mapped_rows`)**  
- **Required**: If the deliverable requires `mapped_rows` (e.g., "Reporting-line detail"), ensure:
  - `load_dictionary` is applied (to attach the account dictionary).
  - `map_lines` is called after `load_dictionary` and any required expansions (e.g., `expand_store`, `expand_account`, `expand_period`).
- **Failure**: If `map_lines` fails (e.g., due to data conflicts), the candidate is voided (R15, R16).

### 4. **Aggregation (`store_totals`)**  
- **Required**: If the deliverable requires `store_totals` (e.g., "Store totals"), apply:
  - `load_dictionary` (to attach the account dictionary).
  - `map_lines` (to generate `mapped_rows`).
  - `aggregate` (to produce `store_totals`).
- **Failure**: If `aggregate` is applied without valid grouping keys (e.g., missing `mapped_rows`), the candidate is voided (R17).

### 5. **Indexing (`account_index`)**  
- **Required**: If the deliverable requires `account_index` (e.g., "Batch index linking source accounts"), apply:
  - `expand_period` (to enable `index_accounts`).
  - `index_accounts` (to generate `account_index`).
- **Failure**: If `index_accounts` is applied when `account_index` is already present, the candidate is voided (R14).

---

## Resolved Cases

- **`expand_store` is sufficient** for deliverables requiring `store_expanded` (R01, R08).
- **`load_dictionary` is required** when `dictionary_attached` is missing (R04, R19).
- **`expand_period` is required** for deliverables requiring `period_expanded` (R03, R18).
- **`map_lines` must follow `load_dictionary`** for mapping tasks (R05, R10).
- **`aggregate` is invalid** if the deliverable requires `source_rows` instead of `store_totals` (R20).

---

## Unresolved Cases

- **`expand_account` vs. `expand_store`**: The order of expansions may vary depending on the deliverable, but `expand_store` must precede `expand_account` in some cases (R02).
- **`map_lines` vs. `aggregate`**: If the deliverable requires `source_rows`, `map_lines` is needed; if it requires totals, `aggregate` is needed. However, the exact data structure for `source_rows` is untested (R20).
- **`index_accounts` vs. `expand_account`**: If `account_index` is already present, `index_accounts` is invalid. However, the necessity of `expand_account` in other contexts remains untested (R09, R14).

---

## Final Notes

- **Single-Use Tools**: Tools like `index_accounts`, `aggregate`, and `map_lines` are single-use. Reapplying them voids the candidate.
- **Failed Submissions**: A failed submission (e.g., `candidate_void`) does **not** invalidate the deliverable for other cases. It only applies to the specific instance.
- **Minimal Calls**: Prioritize tools that generate the required output with the fewest steps (e.g., `expand_store` for `store_expanded`).
```