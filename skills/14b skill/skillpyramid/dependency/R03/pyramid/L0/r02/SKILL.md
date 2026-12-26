---
name: dependency-r03-r02
description: |
  Provisional Skill: Account Expansion for Source Code Materialization
---

### Provisional Skill: Account Expansion for Source Code Materialization

**Supported Rule:**  
To fulfill a work order requiring `account_expanded` (materializing original source account codes), apply the `expand_account` tool **after** ensuring the `dictionary_attached` prerequisite is met. This action directly produces the required output and enables successful publication.

**Applicability:**  
- **Required Output:** `account_expanded` is explicitly needed for the deliverable.  
- **Prerequisite:** `dictionary_attached` must be present (included in `starting_stock`).  
- **Efficiency:** Avoid unnecessary expansions (e.g., `expand_store`) unless other dependencies mandate them. In this case, `expand_store` was not required for the target deliverable.

**Unresolved Cases:**  
- Whether `expand_store` or other expansions are required in workflows with overlapping deliverables (e.g., if `store_totals` were needed).  
- If `dictionary_attached` is missing, `expand_account` would fail, but this case assumes it is already supplied.

**Evidence from Trajectory R02:**  
- `expand_account` (Step 3) produced `account_expanded`, satisfying the required output.  
- `expand_store` (Step 2) was unnecessary for this deliverable but did not block publication.  
- Publication succeeded after `account_expanded` was available, confirming it as the critical step.  

**Alternative Explanations:**  
- The `expand_store` step might have been a redundant action, but the system accepted the workflow regardless.  
- Other orders with different deliverables (e.g., `store_totals`) might require `expand_store` or `aggregate`.  

**Conclusion:**  
Prioritize `expand_account` when `account_expanded` is the target. Avoid unproven expansions to minimize calls.
