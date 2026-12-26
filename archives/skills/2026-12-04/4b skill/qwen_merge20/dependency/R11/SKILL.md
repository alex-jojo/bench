

```markdown
# Skill: Work Order Completion with Conditional Tool Application

## Application Procedure

1. **Inspect the worksheet** to identify available outputs and required deliverables.
2. **Determine the required output** (e.g., `account_expanded`, `store_expanded`, `mapped_rows`, `store_totals`, `source_rows`) based on the task.
3. **Apply tools in the correct order** to generate the required output, ensuring no irreversible failures.
4. **Publish** the worksheet only when the deliverable is met and all prerequisites are satisfied.

---

## Conditional Rules

### 1. **Account-Related Deliverables**
- **`account_expanded`**:  
  - Apply `expand_account` if `account_expanded` is required.  
  - **Exception**: If `account_expanded` is already present in the supplier's batch, `index_accounts` cannot be used (voids the candidate).

- **`account_index`**:  
  - Apply `index_accounts` only if `dictionary_attached` is present and the supplier's batch does not already provide the necessary data (e.g., `account_expanded`).  
  - **Exception**: If the supplier's batch already includes `account_expanded`, `index_accounts` is invalid.

---

### 2. **Store-Related Deliverables**
- **`store_expanded`**:  
  - Apply `expand_store` if `store_expanded` is required.  
  - **Exception**: If `expand_store` is applied when the worksheet is in a state that voids the candidate (e.g., due to prior expansions or conflicts), the work order ends.

- **`store_totals`**:  
  - Apply `index_accounts`, `map_lines`, then `aggregate` to generate `store_totals`.  
  - **Exception**: If `aggregate` is applied after `map_lines`, it may invalidate the worksheet state for `source_rows` deliverables.

---

### 3. **Period-Related Deliverables**
- **`period_expanded`**:  
  - Apply `expand_period` if `period_expanded` is required.  
  - **Exception**: If `expand_period` is applied in a state that voids the candidate (e.g., due to unconfigured period data), the work order ends.

---

### 4. **Reporting-Line Deliverables**
- **`mapped_rows`**:  
  - Apply `load_dictionary` (if `dictionary_attached` is not present), then `index_accounts`, followed by `map_lines`.  
  - **Exception**: If `map_lines` is applied after `load_dictionary`, it voids the candidate.  
  - **Exception**: If `map_lines` is applied without `index_accounts`, it fails.

---

### 5. **Source Rows Deliverables**
- **`source_rows`**:  
  - Ensure no aggregation (e.g., `aggregate`) is applied after `map_lines`.  
  - **Exception**: If `aggregate` is applied after `map_lines`, it may invalidate the worksheet for `source_rows` submission.

---

## Resolved Conflicts

- **`expand_store` vs. `index_accounts`**:  
  - `expand_store` is required for `store_expanded`, but it voids the candidate if applied when the worksheet is in an invalid state.  
  - `index_accounts` is required for `account_index`, but it is invalid if the supplier's batch already includes `account_expanded`.

- **`map_lines` vs. `aggregate`**:  
  - `map_lines` is required for `mapped_rows`, while `aggregate` is required for `store_totals`.  
  - Applying `aggregate` after `map_lines` may conflict with `source_rows` deliverables.

---

## Unresolved Cases

- **`store_expanded` without `expand_store`**:  
  - No alternative tool produces `store_expanded`, so `expand_store` is required. However, its validity depends on the worksheet state, which is not fully specified in all cases.

- **`source_rows` with aggregation**:  
  - The system may require both `source_rows` and `store_totals` for submission, but this is not confirmed in the sources. The conflict between aggregation and `source_rows` remains unverified.

- **`expand_period` in invalid states**:  
  - While `expand_period` is required for `period_expanded`, its validity depends on the worksheet's configuration, which is not fully explored in the sources.

---

## Key Constraints

- **Single-use processing**: Applying a tool after the supplier's batch voids the candidate.  
- **Publication only when valid**: `publish` is allowed only when the worksheet meets the deliverable (e.g., `account_expanded`, `store_expanded`, `mapped_rows`, etc.).  
- **Minimal calls**: Use the fewest tools to achieve the deliverable, avoiding redundant operations.

---

## Example Trajectories

1. **`account_expanded`**:  
   - `inspect` → `expand_account` → `publish` (2 calls, 1 work unit).

2. **`store_expanded`**:  
   - `inspect` → `expand_store` → `publish` (2 calls, 1 work unit).

3. **`mapped_rows`**:  
   - `inspect` → `load_dictionary` → `index_accounts` → `map_lines` → `publish` (4 calls, 3 work units).

4. **`store_totals`**:  
   - `inspect` → `load_dictionary` → `index_accounts` → `map_lines` → `aggregate` → `publish` (5 calls, 4 work units).

5. **`source_rows`**:  
   - `inspect` → `load_dictionary` → `index_accounts` → `map_lines` → `publish` (4 calls, 3 work units).

---

## Notes

- **Irreversible failures**: Tools like `expand_store`, `index_accounts`, or `map_lines` void the candidate if applied in invalid states.  
- **Work unit limits**: Applying tools without sufficient work units has no effect on the worksheet.  
- **Publication validation**: `publish` is only valid when the worksheet meets the deliverable criteria, as confirmed by the terminal state (`task_success`: true).
```