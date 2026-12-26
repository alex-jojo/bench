

### Skill: Sequential Expansion and Indexing for Required Outputs  
**Applicable Rules:**  
1. **Inspect First:** Begin with `inspect` to verify available outputs and prerequisites.  
2. **Expand Groups in Order:** Perform `expand_account`, `expand_period`, and `expand_store` in the sequence required by the target (e.g., account → store → period for `store_expanded`).  
3. **Index or Map as Needed:** Use `index_accounts` for batch indexes or `map_lines` for reporting lines if the target requires it.  
4. **Aggregate for Totals:** Apply `aggregate` if the target is `store_totals`.  
5. **Publish Once Complete:** Submit the worksheet via `publish` after achieving the required output.  

**Unresolved Cases:**  
- **Dictionary Prerequisites:** In trajectories like R11, failing to load `dictionary_attached` before `index_accounts` caused voids. Ensure `load_dictionary` is used when the target depends on it (e.g., `account_index`).  
- **Order Sensitivity:** Expanding `period_expanded` without prior `account_expanded` (e.g., R13) failed. Always expand account groups before period/store groups.  

**Counterexamples Checked:**  
- **R01:** Expanded `account_expanded` → published.  
- **R02:** Expanded `account_expanded` → `store_expanded` → published.  
- **R11:** Attempted `expand_store` without `dictionary_attached` → voided.  
- **R13:** Expanded `period_expanded` without `account_expanded` → voided.  

**Resolution Strategy:**  
- **Preserve Flexibility:** Use `inspect` to adapt to missing outputs.  
- **Prerequisite Checks:** Verify that `load_dictionary` is called before `index_accounts`.  
- **Optimal Steps:** Follow the `listed_tool_order` but prioritize the target-specific tools (e.g., `map_lines` for `mapped_rows`).  

**Key Observations:**  
- Successful trajectories (R01–R07, R09–R10) followed the inspect → expand → publish pattern.  
- Failed trajectories (R11–R14) failed due to missing prerequisites or incorrect expansion order.  

**Skill Output:**  
This skill ensures minimal calls by aligning tool usage with the required output, verifying prerequisites via `inspect`, and adhering to the correct expansion sequence. Resolved cases follow the listed tool order, while unresolved cases (e.g., dictionary loading) require explicit checks.