---
name: dependency-r03-r03
description: |
  Provisional Skill: Direct Expansion with Account Prerequisite
---

### Provisional Skill: Direct Expansion with Account Prerequisite

**Supported Rule:**  
If the required output is an expanded group (e.g., `period_expanded`), expand the period group after ensuring the account group is expanded. This is validated by trajectory **R03**, where expanding `period_expanded` was the final step before publication. The required output was achieved by first expanding `account_expanded` (via `expand-account`) and then `period_expanded`, ensuring prerequisite groups were exposed.

**Observations:**  
- Trajectory **R03** achieved the target (`period_expanded`) by first expanding `account_expanded` (via `expand-account`) and then `period_expanded`.  
- The publication was accepted (`publication_accepted`) after this sequence, confirming the deliverable met the requirements.  
- Redundant expansions (`store_expanded`, `account_expanded`) were performed earlier but not strictly necessary for the target.  

**Unresolved Cases:**  
- **Alternative Explanation:** Expanding other groups (e.g., `store_expanded`, `account_expanded`) might be prerequisites for period expansion in other contexts, but **R03** demonstrates that this is not always required.  
- **Untested Possibility:** If the target required aggregation (`store_totals`) or mapping (`mapped_rows`), additional steps would be necessary. However, this case only involves a single expansion.  

**Applicability:**  
This rule applies when the deliverable explicitly requires an expanded group (e.g., `period_expanded`, `store_expanded`). It applies **only after** ensuring prerequisite groups like `account_expanded` are expanded.  

**Caveat:**  
A single successful instance (e.g., **R03**) cannot establish a universal "always" rule. Other workflows may require additional steps depending on the worksheet's initial state or dependencies.

## Workflow
1. [reuse skill: expand-account | when: account_expanded not available | provides: account_expanded]
2. Apply the `expand_period` tool to the worksheet.
3. Verify that `period_expanded` is now available in `available_outputs`.

## Constraints / Guardrails
- This operation is single-use. Applying it again will void the candidate.
- Ensure that `account_expanded` is available before invoking `expand_period`.
