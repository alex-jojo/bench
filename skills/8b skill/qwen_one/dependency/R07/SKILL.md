

### Reusable Skill: Efficient Work Order Processing via Targeted Tool Sequencing

**Supported Rules:**  
1. **Direct Expansion for Group Keys:**  
   - If the required output is a group expansion (e.g., `period_expanded`, `account_expanded`, `store_expanded`), expand the corresponding group directly after inspecting available outputs.  
   - *Applicability:* Trajectories like R01 (period_expanded), R03 (store_expanded), and R02 (account_expanded) confirm this pattern.  

2. **Indexing Accounts:**  
   - For `account_index`, perform `index_accounts` after ensuring the base worksheet and dictionary (if required) are available.  
   - *Applicability:* R04 and R05 demonstrate this, as `index_accounts` is a prerequisite for mapping lines.  

3. **Mapping Lines:**  
   - To generate `mapped_rows`, first ensure `index_accounts` and `expand_store` (if needed) are completed.  
   - *Applicability:* R05 and R06 show this sequence, where `map_lines` depends on prior expansions and indexing.  

4. **Aggregation for Totals:**  
   - For `store_totals`, perform `map_lines` followed by `aggregate`.  
   - *Applicability:* R07 and R05 validate this, as totals require aggregated mapped data.  

5. **Dictionary Attachment:**  
   - Use `load_dictionary` if the target requires account codes (e.g., `source_rows`, `mapped_rows`).  
   - *Applicability:* R06 and R08 highlight this step as critical for linking accounts to reporting lines.  

**Unresolved Cases:**  
- **Order of Group Expansions:** Some tasks (e.g., R03) expand `period` before `account`, while others (e.g., R13) fail when expanding `store` prematurely. The exact sequence depends on the target’s dependencies, which may require further inspection.  
- **Intermediate Steps:** Trajectories like R07 and R10 show that `aggregate` is optional unless totals are explicitly required.  

**Key Insight:**  
Prioritize the required output and trace dependencies backward to determine the minimal tool sequence. Always inspect available outputs before proceeding to avoid redundant or invalid steps.  

**Example Workflow for `store_totals`:**  
1. `inspect` to confirm `base_worksheet` and `dictionary_attached` are present.  
2. `index_accounts` to link source accounts to keys.  
3. `expand_store` to materialize store keys.  
4. `map_lines` to assign reporting lines.  
5. `aggregate` to produce totals.  
6. `publish` once all dependencies are met.  

This skill optimizes steps by focusing on target-specific prerequisites, ensuring minimal calls while adhering to tool constraints.