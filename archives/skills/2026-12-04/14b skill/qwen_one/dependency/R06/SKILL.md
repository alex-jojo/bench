

### Reusable Skill: **Targeted Output Generation with Dependency Resolution**

**Rule:**  
To complete a work order, identify the **required output** (e.g., `account_expanded`, `mapped_rows`, `store_totals`) and apply the **minimal sequence of processing steps** needed to generate it, ensuring **prerequisites are met** and **existing outputs are reused**. Publish once the required output is achieved.

---

**Applicability & Dependencies:**  
1. **Required Output Mapping:**  
   - `account_expanded` → Use `expand_account`.  
   - `period_expanded` → Use `expand_period`.  
   - `store_expanded` → Use `expand_store`.  
   - `account_index` → Use `index_accounts` (requires `dictionary_attached`).  
   - `mapped_rows` → Use `map_lines` (requires `account_index` and `source_rows`).  
   - `store_totals` → Use `aggregate` (requires `mapped_rows`).  

2. **Prerequisite Checks:**  
   - If `dictionary_attached` is missing, use `load_dictionary` before `index_accounts`.  
   - If `source_rows` is missing, use `expand_store` to generate it.  
   - Always verify prerequisites (e.g., `account_index` before `map_lines`) to avoid voiding the candidate.  

3. **Reuse Existing Outputs:**  
   - Skip steps if the required output or its prerequisites are already in `starting_stock` (e.g., `base_worksheet`, `dictionary_attached`).  

4. **Publish When Ready:**  
   - Submit via `publish` only when the **required output** is present in `available_outputs`.  

---

**Unresolved Alternatives:**  
- **Order of Independent Steps:** Some operations (e.g., `expand_account` and `expand_period`) may be reordered if they do not depend on each other.  
- **Redundant Inspections:** Use `inspect` sparingly; it is only necessary if the available outputs are unclear or if prerequisites are uncertain.  

---

**Counterexamples & Validation:**  
- **Success Case (R03):** Generated `store_expanded` via `expand_account` → `expand_period` → `expand_store` → `publish`.  
- **Failure Case (R11):** Attempted `expand_period` without `dictionary_attached`, leading to a void.  
- **Success Case (R05):** Generated `mapped_rows` via `index_accounts` → `expand_store` → `map_lines` → `publish`.  

**Key Insight:**  
Always prioritize **dependency resolution** before applying a step, and avoid redundant actions by reusing existing outputs.