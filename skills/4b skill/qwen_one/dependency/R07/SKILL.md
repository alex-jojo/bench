

**Skill: Sequential Group Expansion and Tool Application for Work Order Completion**  
**Applicable Rules:**  
1. **Inspect First:** Begin with `inspect` to identify available outputs and prerequisites.  
2. **Expand Groups in Order:** Expand `period`, `account`, and `store` groups sequentially if required by the target (e.g., `period_expanded` for R01, `account_expanded` for R02).  
3. **Apply Required Tool:** Use `index_accounts`, `map_lines`, or `aggregate` only after all prerequisites (e.g., `dictionary_attached`, `account_expanded`) are met.  
4. **Publish Upon Completion:** Submit the worksheet via `publish` once the required output (e.g., `period_expanded`, `store_totals`) is achieved.  

**Unresolved Cases:**  
- **Order Dependency:** If `index_accounts` is called without `dictionary_attached` (R11), the operation fails.  
- **Prerequisite Check:** Expanding `account` before `store` (R12) is critical; otherwise, `index_accounts` may fail.  

**Counterexamples:**  
- **R11:** Failed to load `dictionary_attached` before `index_accounts`, leading to candidate void.  
- **R12:** Attempted `index_accounts` without expanding `account`, causing failure.  

**Key Insight:**  
Always verify prerequisites via `inspect` before applying tools. Expand groups in the order dictated by the target (e.g., `period` → `account` → `store` for most cases) to avoid voids. Use `publish` only when the required output is explicitly achieved (e.g., `period_expanded` in R01).