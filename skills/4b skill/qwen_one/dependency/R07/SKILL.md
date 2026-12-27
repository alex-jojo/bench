

**Skill: Sequential Expansion and Publication for Required Outputs**  
**Applicability:** Use when a work order requires materializing a specific grouping key (e.g., `period_expanded`, `account_expanded`, `store_expanded`) via expansion tools, with dependencies on prerequisite operations and available resources.  

**Rules:**  
1. **Check Required Output:** If the target output (e.g., `period_expanded`) is not already available, perform the corresponding expansion (`expand_period`).  
2. **Prerequisite Order:** Expand period first, then account, then store if needed, ensuring dependencies (e.g., `dictionary_attached` for `index_accounts`) are met.  
3. **Avoid Redundancy:** Skip operations already performed (e.g., `expand_period` if `period_expanded` is present).  
4. **Publish on Success:** Once the required output is achieved, publish the worksheet.  

**Unresolved Cases:**  
- **Dictionary Loading:** If the starting stock lacks `dictionary_attached`, load it before `index_accounts` (e.g., R04, R05).  
- **Tool Conflicts:** If an operation is already applied (e.g., `expand_period`), avoid reapplying it to prevent voiding the candidate (e.g., R01).  
- **Complex Dependencies:** For outputs like `store_totals`, ensure `aggregate` is called after `map_lines` (e.g., R07).  

**Counterexamples:**  
- **R11:** Failed due to missing `dictionary_attached` before `index_accounts`.  
- **R12:** Failed because `index_accounts` was called without expanding `account_expanded`.  
- **R18:** Published but failed due to missing `store_expanded` prerequisites.  

**Trajectory Examples:**  
- **R03:** Expanded `period`, `account`, and `store` in order, then published.  
- **R07:** Indexed accounts, mapped lines, then aggregated for `store_totals`.  
- **R10:** Expanded `account`, `store`, and `period`, then mapped lines and published.  

**Key Insight:**  
Always validate available outputs, respect tool dependencies, and prioritize minimal steps to achieve the required output before publishing.