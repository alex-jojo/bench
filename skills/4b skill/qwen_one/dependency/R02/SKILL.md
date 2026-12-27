

**Skill: Sequential Expansion and Indexing for Required Outputs**  
**Applicability:**  
- **Expanded Groups (period_expanded, store_expanded, account_expanded):** Expand the corresponding group directly.  
- **Index (account_index):** Use `index_accounts` if the supplier's batch includes source accounts.  
- **Mapped Rows (mapped_rows):** After indexing and expanding accounts, apply `map_lines`.  
- **Totals (store_totals):** Aggregate after mapping and indexing.  
- **Dictionary (dictionary_attached):** Load the dictionary if required by the task.  

**Rules:**  
1. **Inspect First:** Begin with `inspect` to confirm available outputs and prerequisites.  
2. **Expand Groups:** If the required output is an expanded group (e.g., `period_expanded`), expand it directly.  
3. **Index Accounts:** If the required output is an index (e.g., `account_index`), use `index_accounts` after ensuring the dictionary is loaded.  
4. **Map Lines:** For `mapped_rows`, ensure `index_accounts` and `expand_account` are completed before applying `map_lines`.  
5. **Aggregate Totals:** For `store_totals`, aggregate after mapping and indexing.  
6. **Dictionary Load:** Load the dictionary (`load_dictionary`) if the task requires it (e.g., for `mapped_rows`).  

**Unresolved Cases:**  
- **Order of Expansion:** When multiple groups (period, store, account) are required, the order may vary (e.g., period → store → account in R03, store → index → account in R10).  
- **Prerequisite Conflicts:** If a tool requires a prerequisite (e.g., `map_lines` needs `dictionary_attached`), ensure it is loaded before proceeding.  

**Example Trajectories:**  
- **R01:** `inspect → expand_period → publish` (required: `period_expanded`).  
- **R03:** `expand_period → expand_store → expand_account → publish` (required: `account_expanded`).  
- **R04:** `inspect → index_accounts → publish` (required: `account_index`).  
- **R05:** `index_accounts → expand_account → map_lines → publish` (required: `mapped_rows`).  

**Key Insight:**  
The skill prioritizes the required output, ensuring all dependencies (e.g., dictionary, expansions) are met before applying the final tool (`publish`). This minimizes redundant steps and avoids voiding operations.