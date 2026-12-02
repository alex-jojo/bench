

**Skill: Sequential Tool Application for Required Output**  
**Applicability:**  
- Use the tool that directly produces the required output (e.g., `expand_store` for `store_expanded`, `load_dictionary` for `dictionary_attached`).  
- Ensure prerequisites (e.g., `load_dictionary` before `map_lines`) are completed.  
- Publish once the required output is achieved.  

**Rules:**  
1. **Direct Tool Mapping:**  
   - `store_expanded` → `expand_store`  
   - `account_expanded` → `expand_account`  
   - `period_expanded` → `expand_period`  
   - `dictionary_attached` → `load_dictionary`  
   - `mapped_rows` → `map_lines`  
   - `store_totals` → `aggregate`  

2. **Prerequisite Order:**  
   - `map_lines` requires `load_dictionary` and expanded period/store.  
   - `aggregate` requires `mapped_rows` and expanded period/store.  

**Unresolved Cases:**  
- Trajectory **R11** failed due to incorrect tool order (`expand_account` before `index_accounts`).  
- Trajectory **R12** failed due to invalid `load_dictionary` use without prior expansions.  

**Validation:**  
- Successful trajectories (R01–R10, R13–R20) followed direct tool mapping and prerequisite order.  
- Failed cases (R11–R12) violated dependencies, highlighting the need for strict tool sequencing.  

**Example:**  
For `period_expanded`, use `expand_period` after `expand_store` and `expand_account` (R03). For `mapped_rows`, ensure `load_dictionary` is done first (R05).  

**Skill Output:**  
Use the tool corresponding to the required output, ensure prerequisites are met, and publish. This approach minimizes calls and avoids voiding by adhering to dependencies.