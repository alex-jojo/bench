

**Skill: Sequential Group Expansion and Publication**  
**Rules:**  
1. **Group Expansion Order:** For required outputs like `store_expanded`, `account_expanded`, or `period_expanded`, expand groups in the order: `expand_store` → `expand_account` → `expand_period`.  
2. **Dictionary Attachment:** If the required output is `dictionary_attached`, use `load_dictionary` directly after inspecting the initial state.  
3. **Mapping and Aggregation:** For outputs like `mapped_rows` or `store_totals`, first load the dictionary, expand relevant groups (e.g., `expand_period`), then apply `map_lines` or `aggregate` as needed.  
4. **Publication:** Always publish after achieving the required output, ensuring all prerequisites (e.g., expanded groups, loaded dictionary) are met.  

**Applicability:**  
- **Success Cases (R01, R02, R03, R07, R08, R10):** Followed group expansion order and published after achieving the target.  
- **Failure Cases (R11, R12, R13, R14):** Failed due to incorrect order (e.g., expanding `expand_period` before `expand_store`) or missing prerequisites.  

**Unresolved Cases:**  
- **R04 (dictionary_attached):** Directly loaded the dictionary without expanding groups, which is valid but not covered by the general rule.  
- **R18 (period_expanded):** Failed due to premature publication, highlighting the need to ensure all expansions are completed before publishing.  

**Key Insight:**  
The skill emphasizes the correct sequence of group expansions and prerequisite checks, ensuring efficient completion of tasks with minimal calls.