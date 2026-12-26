

**Skill: Sequential Group Expansion and Required Processing for Deliverables**  
**Applicable Rules:**  
1. **Expand Groups in Order:** Expand `store`, then `account`, then `period` when required.  
   - Example: For `period_expanded` (R03), expand `store` → `account` → `period`.  
   - Counterexample: R13 failed by skipping `store_expanded` before `period_expanded`.  

2. **Index/Map/Aggregate Based on Output:**  
   - **`account_index`**: Call `index_accounts` directly (R04).  
   - **`mapped_rows`**: Require `index_accounts` and `expand_period` before `map_lines` (R05, R10).  
   - **`store_totals`**: Use `aggregate` after `map_lines` (R07).  

3. **Load Dictionary When Needed:**  
   - If `dictionary_attached` is required (R09, R14), call `load_dictionary` before `index_accounts` or `map_lines`.  
   - Counterexample: R14 failed by skipping `store_expanded` before `load_dictionary`.  

4. **Publish Only When Ready:**  
   - Publish only after all required outputs (e.g., `store_expanded`, `account_index`, `mapped_rows`) are achieved.  
   - Counterexample: R18 failed by publishing before `period_expanded`.  

**Unresolved Cases:**  
- **R11/R12/R13/R14:** Failed due to missing prerequisites (e.g., `dictionary_attached` or `store_expanded` before `period_expanded`).  
- **R15/R17:** Failed by skipping `index_accounts` before `aggregate`.  

**Preserved Alternatives:**  
- For `mapped_rows`, some trajectories (R10, R16) used `expand_account` and `expand_period` before `map_lines`, while others (R05) used `index_accounts` and `expand_period`.  

**Key Insight:**  
Always expand groups in the order `store` → `account` → `period`, then apply `index_accounts`, `map_lines`, or `aggregate` based on the deliverable. Ensure prerequisites (e.g., `dictionary_attached`) are loaded before critical steps. Publish only when all required outputs are materialized.