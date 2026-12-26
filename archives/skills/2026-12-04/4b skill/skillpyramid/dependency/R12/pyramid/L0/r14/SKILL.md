---
name: dependency-r12-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The tool `index_accounts` must not be applied if `account_index` is already present in the worksheet, as its application in this case voided the candidate and ended the order.  

**Observations Establish:**  
- `expand_account` succeeded, adding `account_expanded` to available outputs.  
- `index_accounts` failed irreversibly when called, despite `account_index` being in the starting stock.  
- The failure occurred because `index_accounts` was applied after `account_index` was already available, violating a prerequisite (likely the absence of `account_index`).  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `index_accounts` be valid if `account_index` is explicitly removed before application?  
- **Ruled-Out:** Applying `index_accounts` when `account_index` is already present voids the candidate, as demonstrated in this trajectory.  

**Alternative Explanations:**  
- The failure might stem from a tool-specific constraint (e.g., `index_accounts` requires `account_index` to be unprocessed).  
- The error could be due to a misalignment between the tool’s expected state and the worksheet’s current state, but no further evidence resolves this.  

**Applicability:**  
This rule applies to workflows where `account_index` is preloaded, ensuring `index_accounts` is only used when `account_index` is absent.
