

```markdown
# Skill: Work Order Execution for Deliverables

## Application Procedure
1. **Inspect** the worksheet to verify available outputs and prerequisites.
2. **Determine the required deliverable** (e.g., `store_expanded`, `mapped_rows`, `dictionary_attached`, etc.).
3. **Apply the necessary tools** in the correct order to generate the required output:
   - **For `store_expanded`**: Use `expand_store`.
   - **For `mapped_rows`**: Use `load_dictionary` → `expand_store` → `map_lines`.
   - **For `store_totals`**: Use `load_dictionary` → `map_lines` → `aggregate`.
   - **For `period_expanded`**: Use `expand_period`.
   - **For `account_expanded`**: Use `expand_account`.
   - **For `dictionary_attached`**: Use `load_dictionary`.
4. **Publish** the worksheet only when the required output is present and the deliverable is met.
5. **Avoid reapplying single-use tools** (e.g., `expand_account` after it has been used) to prevent candidate voiding.

---

## Conditional Rules

### 1. **Required Output Dependency**
- **Publication is only allowed** when the required output (e.g., `store_expanded`, `mapped_rows`, `dictionary_attached`) is explicitly present on the worksheet.
- **Single-use tools** (e.g., `expand_account`, `expand_store`) cannot be reapplied once used; reapplication voids the candidate.

### 2. **Order of Operations**
- **`load_dictionary` must precede `map_lines`** to ensure `dictionary_attached` is available for mapping.
- **`expand_store` must precede `map_lines`** to ensure `store_expanded` is available for mapping.
- **`aggregate` must follow `map_lines`** to generate `store_totals` when required.

### 3. **Tool-Specific Requirements**
- **`expand_period`** is required for `period_expanded`, but its failure (e.g., due to unmet prerequisites) voids the candidate.
- **`index_accounts`** is only valid if `account_index` is not already present in the starting stock.
- **`map_lines`** requires `dictionary_attached` and `store_expanded` (or `period_expanded`, `account_expanded`) to function correctly.

### 4. **Exception Handling**
- If `expand_store` fails (e.g., due to missing data), the candidate is voided, and alternative paths (e.g., `aggregate`) are not valid for deliverables requiring `store_expanded`.
- If `load_dictionary` is already attached (e.g., from the base worksheet), reapplying it voids the candidate.

---

## Unresolved Cases

1. **`dictionary_attached` Sufficiency**: 
   - Whether `dictionary_attached` alone is sufficient for all deliverables (e.g., `mapped_rows`) remains unverified. Some cases require additional steps (e.g., `map_lines`).

2. **Alternative Paths for `mapped_rows`**:
   - Could `expand_account` or `expand_period` be used before `map_lines` to generate `mapped_rows`? This is untested and not confirmed by the sources.

3. **`store_expanded` vs. `store_totals`**:
   - The trajectory in R04 confirms that `store_expanded` is required for publication, but whether `store_totals` could substitute it in other contexts is unresolved.

4. **`expand_period` Validity**:
   - In R11, `expand_period` failed due to unmet prerequisites, but its validity for other deliverables (e.g., period-specific reporting) is untested.

5. **`map_lines` Prerequisites**:
   - While `dictionary_attached` is required, the exact relationship between `map_lines` and `store_expanded`/`period_expanded` is not fully clarified in the sources.

---

## Notes
- **Minimum Calls**: Prioritize efficiency by applying only necessary tools (e.g., `load_dictionary` + `publish` for `dictionary_attached`).
- **Failure Handling**: If a tool fails (e.g., `expand_period`), the candidate is voided, and the order ends immediately.
- **Validation**: Always verify that the worksheet meets the deliverable criteria before publishing.
```