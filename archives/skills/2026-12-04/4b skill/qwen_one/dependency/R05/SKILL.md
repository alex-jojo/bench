

**Skill: Sequential Expansion and Load for Required Output**  
**Applicability**: Use when the target output requires expanding a specific group (account, period, store) or loading a dictionary, followed by publishing.  

**Rules**:  
1. **Inspect First**: Begin with `inspect` to confirm available outputs and prerequisites.  
2. **Expand/Load in Order**:  
   - For `account_expanded`: Use `expand_account`.  
   - For `period_expanded`: Use `expand_period`.  
   - For `store_expanded`: Use `expand_store`.  
   - For `dictionary_attached`: Use `load_dictionary` (if not already present).  
   - Ensure dependencies (e.g., `load_dictionary` before `map_lines`) are met.  
3. **Publish**: After completing required steps, use `publish` to submit the worksheet.  

**Unresolved Cases**:  
- **Conflicting Prerequisites**: If `expand_account` or `load_dictionary` is already applied, avoid reusing them to prevent voiding the candidate.  
- **Missing Prerequisites**: If a tool (e.g., `map_lines`) requires prior steps (e.g., `load_dictionary`), failure to complete them results in publication rejection.  

**Examples**:  
- **R01**: `expand_account` → `publish` (directly meets `account_expanded`).  
- **R05**: `load_dictionary` → `expand_store` → `map_lines` → `publish` (for `mapped_rows`).  
- **R03**: `expand_account`, `expand_period`, `expand_store` → `publish` (for `store_expanded`).  

**Counterexamples**:  
- **R11**: Failed to apply `index_accounts` before `expand_period`, leading to void.  
- **R18**: Published without `store_expanded`, resulting in rejection.  

**Resolution Strategy**: Always verify prerequisites via `inspect` and follow the listed_tool_order for dependencies. Reuse existing outputs where possible to minimize calls.