

**Skill: Sequential Expansion and Indexing for Targeted Output**  
**Applicability:**  
1. **Expand Required Group First:** For targets requiring expansion (e.g., `account_expanded`, `store_expanded`, `period_expanded`), initiate the corresponding `expand_*` tool immediately.  
   - Example: `expand_account` for `account_expanded` (R01, R02, R03).  
2. **Index Accounts When Needed:** If the target is an index (`account_index`), use `index_accounts` directly after ensuring the dictionary is attached (R04, R09).  
3. **Map Lines After Indexing:** For `mapped_rows`, sequence `index_accounts` and relevant expansions (`expand_period`, `expand_store`) before `map_lines` (R05, R06).  
4. **Aggregate for Totals:** For `store_totals`, apply `aggregate` after mappings and expansions (R07).  
5. **Load Dictionary When Required:** If the starting stock includes `dictionary_attached`, use `load_dictionary` before indexing or mapping (R04, R09).  

**Unresolved Cases:**  
- **Order of Expansions:** Trajectories like R03 (expand_account → expand_store → expand_period) vs. R02 (expand_account → expand_store) show conflicting expansion orders. Further analysis is needed to determine if dependencies (e.g., period expansion for store totals) dictate this.  
- **Failed Trajectories (R11, R12):** These failed due to missing prerequisites (e.g., dictionary not loaded before expanding_store). The skill must explicitly check for required prerequisites before applying tools.  

**Rules Checked Against Counterexamples:**  
- **R03** (successful) follows expansion order, while **R11** (failed) skips dictionary loading, violating the "load dictionary when required" rule.  
- **R05** (successful) uses `index_accounts` and `expand_period` before `map_lines`, aligning with the "map lines after indexing" rule.  

**Actionable Insight:**  
Prioritize tool order based on target type and starting stock. Always verify prerequisites (e.g., dictionary, index) before expansions or mappings. Use `inspect` to confirm available outputs and adjust steps dynamically.