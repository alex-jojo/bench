---
name: dependency-r12-r14
description: |
  Provisional Skill: Avoid Redundant Processing Based on Starting Stock
---

### Provisional Skill: Avoid Redundant Processing Based on Starting Stock

**Supported Rules:**
- **Observation:** If an output is listed in `starting_stock` (e.g., `account_index`), applying the tool that generates it (e.g., `index_accounts`) will **permanently void the candidate** and end the order.  
- **Applicability:** Always check `starting_stock` before invoking tools. For example, if `account_index` is in `starting_stock`, skip `index_accounts`.  
- **Unresolved Cases:** The trajectory does not confirm whether `index_accounts` is required if `account_index` is missing. This remains untested.  

**Evidence from Trajectory R14:**  
- `account_index` was in `starting_stock`, but `index_accounts` was still applied, causing a void.  
- The system rules out reusing tools for outputs already present in `starting_stock`.  

**Alternative Explanations:**  
- If `account_index` were missing, `index_accounts` might have been necessary. However, this scenario is untested here.  

**Actionable Insight:**  
Reuse only outputs explicitly listed in `available_outputs` or `starting_stock`. Skip tools whose outputs are already supplied to avoid voiding the candidate.
