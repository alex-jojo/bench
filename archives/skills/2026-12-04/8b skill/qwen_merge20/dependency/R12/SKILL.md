

```markdown
# Financial Data Processing Skill for Deliverables

## Application Procedure
1. **Inspect Initial State**  
   Use `inspect` to determine available outputs in `starting_stock` and identify missing prerequisites.  
   - If `dictionary_attached` is not present, apply `load_dictionary` first.  
   - If `source_rows` or `mapped_rows` are required, ensure `expand_account`, `expand_store`, and `expand_period` are applied to unlock data.  
   - Check for pre-existing expanded groups (e.g., `account_expanded`) to avoid redundant steps.  

2. **Determine Deliverable Type**  
   Based on the target output, follow these rules:  
   - **`account_expanded`**: Apply `expand_account` directly.  
   - **`store_expanded`**: Apply `expand_store` after ensuring `dictionary_attached` is available.  
   - **`period_expanded`**: Apply `expand_period` after unlocking `source_rows` via required expansions.  
   - **`mapped_rows`**:  
     - Load `dictionary_attached` (if missing).  
     - Expand `store_expanded` and `period_expanded` (if not already present).  
     - Apply `map_lines` using `account_index` (if available).  
   - **`store_totals`**:  
     - Load `dictionary_attached` (if missing).  
     - Expand `store_expanded` and `period_expanded` (if not already present).  
     - Apply `map_lines` and `aggregate` in sequence.  
   - **`dictionary_attached`**: Apply `load_dictionary` if not present in `starting_stock`.  
   - **`source_rows`**: Expand `account`, `store`, and `period` groups in sequence.  

3. **Publish When Ready**  
   - Confirm the deliverable output (e.g., `store_totals`, `mapped_rows`) is in `available_outputs`.  
   - Apply `publish` only after all prerequisites are met.  

---

## Conditional Rules
- **Prerequisite Checks**:  
  - `map_lines` requires `dictionary_attached`, `account_index`, and `source_rows` (if not pre-supplied).  
  - `aggregate` requires `mapped_rows` to generate `store_totals`.  
  - `expand_period` depends on `source_rows` being unlocked via prior expansions.  
  - `expand_store` must follow `dictionary_attached` and `account_index` if dependencies are missing.  

- **Single-Use Constraints**:  
  - Reapplying a tool (e.g., `expand_account`) after it has been used voids the candidate.  
  - Missing prerequisites (e.g., `dictionary_attached`) irreversibly block downstream steps.  

- **Precedence Rules**:  
  - `load_dictionary` must precede `map_lines` and `index_accounts`.  
  - `expand_period` must occur before `map_lines` if `source_rows` are not pre-supplied.  
  - `index_accounts` requires `account_expanded` or `account_index` to be available.  

---

## Unresolved Cases
1. **Ambiguous Prerequisites**:  
   - The necessity of `expand_account` for `map_lines` is untested in cases where `account_index` is pre-supplied.  
   - Whether `dictionary_attached` can be implicitly available via other tools (e.g., `index_accounts`) remains unconfirmed.  

2. **Order Flexibility**:  
   - The sequence of `expand_store` vs. `expand_period` for `source_rows` is not universally validated.  
   - Alternative workflows (e.g., `aggregate` before `map_lines`) may succeed in specific contexts but are not tested.  

3. **Edge Cases**:  
   - If `dictionary_attached` is already present in `starting_stock`, `load_dictionary` is redundant but not explicitly prohibited.  
   - Deliverables like `store_expanded` may require additional steps (e.g., `inspect`) if prerequisites are missing.  

4. **Failure Scenarios**:  
   - A failed `expand_period` (e.g., R13) does not confirm it is always required for `source_rows`—alternative paths (e.g., `map_lines` first) may work.  
   - Voided candidates (e.g., R11) could stem from unlisted prerequisites or supplier-provided outputs.  

---

## Notes
- **Generalization Caution**: This skill applies to the observed instance (R12) and its dependencies. Generalization requires validation in other workflows.  
- **Efficiency**: Skipping redundant expansions (e.g., when `account_expanded` is pre-supplied) reduces calls but may fail in other contexts.  
- **Failure Interpretation**: A failed step (e.g., `map_lines`) indicates a missing prerequisite, not an invalid tool.  
```