---
name: dependency-r05-r14
description: |
  Provisional Skill: **Avoid Reapplying Operations with Preexisting Outputs**
---

### Provisional Skill: **Avoid Reapplying Operations with Preexisting Outputs**

**Supported Rules and Observations:**  
- **Observation (R14):** Attempting `index_accounts` after `account_index` was already in `starting_stock` voided the candidate. This confirms that **reapplying an operation whose output is already present (via starting_stock or prior steps) is invalid** and ends the order.  
- **Applicability:** Always check `available_outputs` before invoking a tool. If the tool’s output is already present, skip it to avoid voiding the candidate.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Using `index_accounts` when `account_index` is preloaded (as in R14).  
- **Untested:** Whether expanding other groups (e.g., `expand_store`, `expand_period`) or using `map_lines` could generate `source_rows` (the required output). The trajectory did not attempt these steps, so their efficacy remains unproven.  

**Alternative Explanations:**  
- The `source_rows` requirement might depend on unexpanded groups or unmapped data. However, since `map_lines` (which produces `mapped_rows`) was never invoked, it is unclear if this would resolve the missing `source_rows`.  

**Actionable Insight:**  
Prioritize expanding groups (`expand_account`, `expand_store`, `expand_period`) and mapping lines (`map_lines`) to generate intermediate outputs before attempting aggregation or publication. Always verify `available_outputs` to avoid redundant operations.
