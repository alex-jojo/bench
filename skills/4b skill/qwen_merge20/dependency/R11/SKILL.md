

```markdown
# Skill: Work Order Execution for Deliverables

## Application Procedure
1. **Inspect** the worksheet to confirm available outputs and required deliverables.
2. **Identify** the target output (e.g., `store_expanded`, `account_index`, `mapped_rows`, etc.).
3. **Apply tools** in the correct sequence based on the target output and dependencies.
4. **Publish** when the worksheet meets the deliverable criteria.

---

## Conditional Rules

### 1. **Account-Related Deliverables**
- **`account_expanded`**:  
  - **Required Tool**: `expand_account` (no alternative tools produce this output).  
  - **Condition**: Use `expand_account` if `account_expanded` is the target output.  
  - **Exception**: If `account_index` is already present (via `index_accounts`), `expand_account` is not required.  

- **`account_index`**:  
  - **Required Tool**: `index_accounts` (no alternative tools produce this output).  
  - **Condition**: Use `index_accounts` if `account_index` is the target output.  
  - **Exception**: If `dictionary_attached` is already present (from `load_dictionary`), `index_accounts` may still be required.  

### 2. **Store-Related Deliverables**
- **`store_expanded`**:  
  - **Required Tool**: `expand_store` (no alternative tools produce this output).  
  - **Condition**: Use `expand_store` if `store_expanded` is the target output.  
  - **Dependency**: Must be preceded by `expand_account` or `expand_period` to avoid candidate voiding (as in R11).  

- **`store_totals`**:  
  - **Required Tools**: `index_accounts`, `map_lines`, `aggregate` (in sequence).  
  - **Condition**: Use `aggregate` if `store_totals` is the target output.  
  - **Exception**: If `store_expanded` is already present, `aggregate` may not be required.  

### 3. **Period-Related Deliverables**
- **`period_expanded`**:  
  - **Required Tool**: `expand_period` (no alternative tools produce this output).  
  - **Condition**: Use `expand_period` if `period_expanded` is the target output.  
  - **Dependency**: Must be preceded by `expand_account` or `expand_store` (as in R13).  

### 4. **Mapping and Aggregation Deliverables**
- **`mapped_rows`**:  
  - **Required Tools**: `index_accounts`, `map_lines` (in sequence).  
  - **Condition**: Use `map_lines` if `mapped_rows` is the target output.  
  - **Dependency**: `index_accounts` must be applied first.  

- **`store_totals` via Aggregation**:  
  - **Required Tools**: `index_accounts`, `map_lines`, `aggregate` (in sequence).  
  - **Condition**: Use `aggregate` if `store_totals` is the target output and `mapped_rows` is available.  

### 5. **Dictionary and Indexing**
- **`dictionary_attached`**:  
  - **Required Tool**: `load_dictionary` (no alternative tools produce this output).  
  - **Condition**: Use `load_dictionary` if `dictionary_attached` is the target output.  
  - **Exception**: If `dictionary_attached` is already present (from starting_stock), `load_dictionary` is not required.  

---

## Unresolved Cases
1. **`expand_store` vs. `expand_account`/`expand_period`**:  
   - R11 shows that `expand_store` requires prior expansion of an account or period group to avoid candidate voiding. However, no general rule exists for cases where store expansion is not dependent on account/period groups.  

2. **`map_lines` vs. `aggregate`**:  
   - R15 and R17 indicate that `map_lines` is required for `mapped_rows`, while `aggregate` is invalid for this deliverable. However, no evidence resolves whether `aggregate` could produce `mapped_rows` in other contexts.  

3. **`source_rows` Generation**:  
   - R18 and R20 show that `source_rows` is critical for deliverables like "Deliver one original posting per row," but no tool explicitly generates it. The trajectory in R08 suggests that `source_rows` emerges after period expansion, but this is not a general rule.  

4. **`expand_account` vs. `expand_store`**:  
   - R02 and R08 show that `expand_store` is required for store-related deliverables, but no rule exists to distinguish between account and store expansions in cases where both are needed.  

---

## Notes
- **Single-use Processing**: Tools like `expand_account`, `expand_store`, and `aggregate` are single-use. Reapplying them voids the candidate.  
- **Work Unit Constraints**: Apply tools only when work units are available.  
- **Publication**: Publish only when the worksheet meets the deliverable criteria (e.g., `store_expanded`, `account_index`, or `mapped_rows`).  
- **Candidate Voiding**: Any tool failure (e.g., missing prerequisites) voids the candidate and ends the order.  

This skill synthesizes the required steps, dependencies, and exceptions from the sources, ensuring minimal calls and correct deliverables.  
```