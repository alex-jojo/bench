

### Reusable Skill for Ledger Work Orders

**Rule:**  
To complete a work order, identify the required output (e.g., `period_expanded`, `store_expanded`, `mapped_rows`, etc.) and execute the minimal sequence of steps to generate it, ensuring prerequisites are met. Publish only when the required output is present in `available_outputs`.

---

#### **Supported Rules**  
1. **Expansion for Key Materialization**  
   - **If required_output is `period_expanded`**:  
     - Perform `expand_period`.  
   - **If required_output is `store_expanded`**:  
     - Perform `expand_store`.  
   - **If required_output is `account_expanded`**:  
     - Perform `expand_account`.  

2. **Dictionary and Indexing**  
   - **If required_output is `dictionary_attached`**:  
     - Perform `load_dictionary`.  
   - **If required_output is `account_index`**:  
     - Perform `index_accounts` after `expand_account` (if `account_expanded` is missing).  

3. **Mapping and Aggregation**  
   - **If required_output is `mapped_rows`**:  
     - Ensure `dictionary_attached`, `account_index`, and `source_rows` are present.  
     - Perform `map_lines`.  
   - **If required_output is `store_totals`**:  
     - Ensure `mapped_rows` is present.  
     - Perform `aggregate`.  

4. **Publication**  
   - **Publish only when `required_output` is in `available_outputs`.**  
   - **Do not publish if prerequisites for `required_output` are missing (e.g., `mapped_rows` without `dictionary_attached`).**

---

#### **Applicability**  
- **Success Cases**:  
  - **R01–R06, R08–R10**: Required outputs were achieved via direct expansion (e.g., `expand_period` for `period_expanded`) or sequential processing (e.g., `load_dictionary` → `map_lines` for `mapped_rows`).  
  - **R03**: Expanded `account`, `period`, and `store` in sequence to meet `account_expanded` target.  

- **Failure Cases**:  
  - **R11–R12**: Attempted `expand_store` or `load_dictionary` without ensuring prerequisites (e.g., missing `account_index` or `dictionary_attached`).  
  - **R17–R20**: Published prematurely (e.g., `aggregate` before `map_lines`) or skipped required steps (e.g., `index_accounts` before `map_lines`).  

---

#### **Unresolved Alternatives**  
- **Prerequisite Ambiguity**:  
  - For `map_lines`, some trajectories (e.g., **R05**) used `load_dictionary` before `expand_account`, while others (e.g., **R06**) used `index_accounts` first. Both sequences succeeded, suggesting flexibility.  
  - **Rule**: If `account_index` is in `starting_stock`, prioritize `load_dictionary` → `map_lines`. Otherwise, expand `account` → `index_accounts` → `load_dictionary` → `map_lines`.  

- **Efficiency Trade-offs**:  
  - **R09**: Used `inspect` before `expand_account`, but this step was unnecessary.  
  - **Rule**: Skip `inspect` if the required tool (e.g., `expand_period`) is unambiguous and prerequisites are known.  

---

**Implementation Notes**:  
- Always verify `available_outputs` after each step to avoid redundant actions.  
- Use `inspect` to resolve ambiguity in prerequisite fulfillment.  
- Prioritize publication only after confirming the required output is present and all dependencies are satisfied.