

### Reusable Skill: **Sequential Processing with Prerequisite Checks**

**Supported Rules:**  
1. **Inspect First:** Begin by using `inspect` to identify available outputs and missing prerequisites.  
2. **Expand Groups:** For targets requiring expanded groups (e.g., `store_expanded`, `period_expanded`), expand the relevant group (e.g., `expand_store`, `expand_period`) only if the prerequisite outputs (e.g., `account_expanded`) are already available.  
3. **Index Accounts:** If the target requires an `account_index`, use `index_accounts` after ensuring `account_expanded` and `dictionary_attached` are present.  
4. **Map Lines:** For `mapped_rows`, use `map_lines` after `index_accounts` and `expand_period` (or other required expansions).  
5. **Aggregate Totals:** For `store_totals`, use `aggregate` after `map_lines` and ensuring all grouping keys (e.g., period, store) are expanded.  
6. **Load Dictionary:** If `dictionary_attached` is a prerequisite, use `load_dictionary` before operations dependent on it (e.g., `index_accounts`).  
7. **Publish Only When Ready:** Publish only after the required output is fully generated and all dependencies are satisfied.  

**Applicability:**  
- Works for targets requiring expansions (`account_expanded`, `store_expanded`, `period_expanded`), indexing (`account_index`), mapping (`mapped_rows`), or aggregation (`store_totals`).  
- Ensures prerequisites (e.g., `dictionary_attached`, `account_expanded`) are met before dependent operations.  

**Unresolved Cases:**  
- **Order of Expansions:** While expanding `account`, `store`, and `period` groups is common, the order may vary (e.g., R03 vs. R08). The skill assumes the correct order is inferred from the target’s dependencies.  
- **Optional Steps:** Some trajectories (e.g., R09) bypass intermediate steps (e.g., `expand_period`) if the target only requires a specific output. The skill allows skipping non-essential steps if the required output is already available.  
- **Prerequisite Conflicts:** If a step fails (e.g., R11), the skill preserves the error and avoids further invalid operations, ensuring the order does not proceed with voided candidates.  

**Examples:**  
- **Success (R03):** Expand `account`, `store`, then `period` before publishing `period_expanded`.  
- **Failure (R11):** Attempting `expand_store` without `dictionary_attached` leads to a void, highlighting the need for prerequisite checks.  

**Key Insight:**  
The skill prioritizes inspecting the current state, applying operations in dependency order, and avoiding invalid steps. It adapts to varying targets while ensuring prerequisites are met, resolving conflicts through inspection and error handling.