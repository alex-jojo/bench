

**Skill: Expand and Process Groups for Required Output**  
**Applicability:**  
1. **Inspect** the worksheet to identify available outputs and required prerequisites.  
2. **Expand** relevant groups (store, period, account) in the order dictated by the target (e.g., store → period → account for "account_expanded").  
3. **Apply** the appropriate tool (e.g., `index_accounts`, `map_lines`, `aggregate`) to generate the required output.  
4. **Publish** once the target output is materialized.  

**Rules:**  
- **Expand Groups Sequentially:** For targets like `store_expanded`, `period_expanded`, or `account_expanded`, expand groups in the order of store → period → account (e.g., R03, R08).  
- **Use Index/Map Tools:** For outputs like `account_index` (R04) or `mapped_rows` (R05), apply `index_accounts` or `map_lines` after expanding relevant groups.  
- **Load Dictionary if Needed:** For targets requiring `dictionary_attached` (R09), load the dictionary before expanding groups.  
- **Aggregate for Totals:** For outputs like `store_totals` (R07), use `aggregate` after mapping lines.  

**Unresolved Cases:**  
- **Order Ambiguity:** Some trajectories (e.g., R10) require expanding `period` before `account`, while others (R03) expand `store` first. This suggests that group expansion order depends on the target’s dependencies.  
- **Failed Attempts:** Trajectories like R11 and R12 failed due to invalid operations (e.g., `expand_period` without `dictionary_attached`), highlighting the need to verify prerequisites.  

**Examples:**  
- **R01:** `expand_store` → `publish` (direct).  
- **R05:** `index_accounts` → `expand_account` → `map_lines` → `publish`.  
- **R07:** `index_accounts` → `map_lines` → `aggregate` → `publish`.  

**Validation:**  
- **Success:** All trajectories with `task_success: true` followed the expand-process-publish pattern.  
- **Failure:** Trajectories with errors (e.g., R11) failed due to missing prerequisites or invalid operations, emphasizing the need to check available outputs before expanding.  

**Skill Outcome:**  
This skill ensures minimal calls by leveraging group expansions, tool applications, and inspections to achieve the target output efficiently. Resolved cases follow the pattern, while unresolved cases require further analysis of dependencies.