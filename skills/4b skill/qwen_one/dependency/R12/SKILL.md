

**Skill: Sequential Group Expansion and Dictionary Loading for Required Outputs**  

**Rules:**  
1. **Expand Groups in Order**: For required outputs like `account_expanded`, `store_expanded`, or `period_expanded`, expand groups in the sequence: `expand_account` → `expand_store` → `expand_period`.  
   - Example: `period_expanded` requires prior `account_expanded` and `store_expanded`.  

2. **Load Dictionary When Needed**: If the required output is `dictionary_attached` or requires mapping (e.g., `mapped_rows`), use `load_dictionary` before mapping or aggregation.  

3. **Map/Aggregate After Prerequisites**: For outputs like `mapped_rows` or `store_totals`, ensure:  
   - `load_dictionary` is completed.  
   - Relevant groups (`account`, `store`, `period`) are expanded.  
   - Use `map_lines` or `aggregate` after prerequisites.  

4. **Publish Only When Ready**: Use `publish` only after all required outputs are generated and prerequisites are met.  

**Applicability:**  
- **Success Cases**: Trajectories R01–R10 (e.g., R02: `store_expanded` via `expand_account` → `expand_store` → `publish`).  
- **Failure Cases**: Trajectories R11–R13 (e.g., R11: `store_expanded` failed due to missing `index_accounts` before `expand_store`).  

**Unresolved Cases:**  
- **R18**: `period_expanded` failed despite expanding `account` and `store`, suggesting missing dictionary or mapping steps.  
- **R19**: `dictionary_attached` failed after `expand_period` without proper prerequisites.  

**Citations:**  
- **R01**: `expand_account` → `publish` for `account_expanded`.  
- **R03**: `expand_account` → `expand_store` → `expand_period` for `period_expanded`.  
- **R04**: `load_dictionary` for `dictionary_attached`.  
- **R05**: `load_dictionary` → `expand_period` → `map_lines` for `mapped_rows`.  

**Note:** Always inspect the worksheet first to confirm available outputs and prerequisites. Avoid voiding the candidate by ensuring no prior use of the same tool.