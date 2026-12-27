---
name: dependency-r01-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The application of the `index_accounts` tool when the `account_index` is already present in the starting stock voids the candidate, ending the order. This is evidenced by the trajectory where `index_accounts` was called, leading to a `candidate_void` and irreversible failure.  

**Established Conditions:**  
- The `account_index` is preloaded in the starting stock (`starting_stock`: `["base_worksheet", "account_index"]`).  
- Using `index_accounts` (which produces `account_index`) when it is already available triggers a void, as per the rule that reapplying processed operations voids the candidate.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Ruled-Out:** Reusing `index_accounts` when `account_index` is already present (as in this trajectory) is invalid and voids the candidate.  
- **Untested:** Whether `index_accounts` can be applied in a context where the `account_index` is not preloaded (e.g., when the tool is the first step in a new order) remains unverified.  

**Alternative Explanations:**  
- The failure could also result from missing prerequisites (e.g., `base_worksheet` not being fully expanded), but the trajectory explicitly shows `base_worksheet` is available.  
- The void may stem from a conflict between the preloaded `account_index` and the tool’s intended reprocessing, though the public interface does not clarify this.  

**Applicability:**  
This rule applies to any scenario where a tool producing an output (e.g., `index_accounts`) is applied when that output is already present in the starting stock.
