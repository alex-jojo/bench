

**Skill: Sequential Expansion and Publication for Required Outputs**  
**Applicable Rules:**  
1. **Identify Required Output:** Use the tool that directly produces the target output (e.g., `expand_store` for `store_expanded`, `load_dictionary` for `dictionary_attached`).  
2. **Inspect First:** Begin with `inspect` to confirm available outputs and prerequisites.  
3. **Order-Dependent Prerequisites:**  
   - **Expansions:** Expand groups in order of `store`, `period`, `account` if required.  
   - **Dictionary/Mapping:** Load `dictionary_attached` before `map_lines`, and `index_accounts` before `expand_account`.  
4. **Publish When Ready:** Use `publish` only after the required output is materialized (e.g., `store_expanded`, `mapped_rows`).  

**Unresolved Cases:**  
- **R11:** Failed due to premature `expand_period` without `index_accounts`.  
- **R12:** Failed due to premature `load_dictionary` without expanding `period`/`account`.  
- **R13:** Failed due to premature `expand_account` without `store` expansion.  

**Examples:**  
- **R01:** `inspect` → `expand_store` → `publish` (store_expanded).  
- **R05:** `load_dictionary` → `expand_account` → `map_lines` → `publish` (mapped_rows).  
- **R07:** `load_dictionary` → `map_lines` → `aggregate` → `publish` (store_totals).  

**Key Insight:**  
Always sequence operations based on tool dependencies and starting stock. Use `inspect` to validate prerequisites before applying tools. Publish only when the required output is explicitly achieved.