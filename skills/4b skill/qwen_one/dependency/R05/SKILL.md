

**Skill: Expand Required Group and Publish**  
**Rules:**  
1. **Expand Group**: For required outputs like `account_expanded`, `period_expanded`, or `store_expanded`, perform the corresponding `expand_account`, `expand_period`, or `expand_store` tool.  
2. **Load Dictionary**: If the required output is `dictionary_attached` or requires mapping (e.g., `mapped_rows`), first load the dictionary with `load_dictionary`.  
3. **Map/Aggregate**: For `mapped_rows`, use `map_lines` after loading the dictionary and expanding relevant groups. For `store_totals`, use `aggregate` after mapping.  
4. **Publish**: Once the required output is achieved, use `publish` to submit the worksheet.  

**Applicability:**  
- **Expand Group**: Directly apply to `account_expanded`, `period_expanded`, or `store_expanded` requirements.  
- **Load Dictionary**: Required for `dictionary_attached` or when mapping (e.g., `mapped_rows`).  
- **Map/Aggregate**: Apply when the output depends on mapping or aggregation (e.g., `mapped_rows`, `store_totals`).  

**Unresolved Cases:**  
- **Order Dependency**: Some trajectories failed due to incorrect expansion order (e.g., R11: `expand_period` failed without prerequisite `account_index`).  
- **Prerequisite Checks**: Need to inspect available outputs (e.g., `inspect`) before expanding to ensure prerequisites are met.  

**Examples:**  
- **R01**: `expand_account` → `publish`.  
- **R05**: `load_dictionary` → `expand_store` → `map_lines` → `publish`.  
- **R07**: `load_dictionary` → `map_lines` → `aggregate` → `publish`.  

**Key Insight:**  
Always verify available outputs via `inspect` and ensure prerequisite tools (e.g., `index_accounts`, `load_dictionary`) are completed before expanding or mapping.