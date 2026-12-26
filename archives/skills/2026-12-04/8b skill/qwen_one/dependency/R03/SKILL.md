

### Reusable Skill: **Target-Driven Operation Sequencing with Dependency Checks**

**Rules:**
1. **Identify Required Output:**  
   - If the target is `store_expanded`, `account_expanded`, or `period_expanded`, expand the corresponding group **first** (e.g., `expand_store`, `expand_account`, `expand_period`).  
   - If the target is `account_index`, directly call `index_accounts` **after** ensuring `dictionary_attached` is available (via `load_dictionary` if missing).  
   - If the target is `mapped_rows`, sequence: `index_accounts` → `expand_account` → `expand_period` → `map_lines`.  
   - If the target is `store_totals`, sequence: `index_accounts` → `map_lines` → `aggregate`.  

2. **Dependency Handling:**  
   - **Load Dictionary First:** If `dictionary_attached` is not in starting_stock, call `load_dictionary` before indexing or mapping.  
   - **Avoid Premature Publication:** Only publish after the required output is explicitly generated (e.g., `store_expanded` or `mapped_rows`), not intermediate steps like `account_expanded`.  

3. **Error Mitigation:**  
   - **Inspect First:** Begin with `inspect` to confirm available outputs and avoid redundant steps.  
   - **Check for Voided Candidates:** If a step fails (e.g., `expand_period` voids the candidate), re-evaluate prerequisites (e.g., missing `dictionary_attached`).  

**Unresolved Cases:**  
- **Conflicting Dependencies:** For targets like `mapped_rows`, some trajectories (e.g., R05) expand `period` before `account`, while others (R06) expand `account` first. The optimal order depends on the specific dataset but generally follows `account` → `period` for mapping.  
- **Unnecessary Steps:** Trajectories like R01 publish after expanding `store` directly, but others (e.g., R07) require additional steps (e.g., `aggregate`). The skill assumes minimal steps unless the target explicitly requires aggregation.  

**Applicability:**  
This skill applies to all work orders requiring expanded groups, indexes, or mapped data. It prioritizes dependency resolution and avoids voiding candidates by ensuring prerequisites (e.g., `dictionary_attached`) are met before critical operations.