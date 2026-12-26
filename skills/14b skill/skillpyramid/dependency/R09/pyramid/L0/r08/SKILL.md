---
name: dependency-r09-r08
description: |
  Provisional Skill: Expand Account Group to Unlock Source Rows
---

### Provisional Skill: Expand Account Group to Unlock Source Rows

**Observations:**  
In trajectory R08, expanding the account group (`expand_account`) was critical to generate `source_rows`, which is explicitly required for the deliverable ("Deliver one original posting per row..."). The `source_rows` output became available only after `expand_account` was executed (step 3), and the successful publication (step 4) depended on this output being present. The prior expansions of `store` and `period` groups (`expand_store`, `expand_period`) prepared structural prerequisites but did not directly produce the required `source_rows`.

**Supported Rule:**  
Expanding the account group is necessary to unlock `source_rows` when it is a required output. This step must occur before publication.

**Applicability:**  
This rule applies when the deliverable explicitly demands `source_rows` and the worksheet lacks them initially. The order of expansions (e.g., `store` → `period` → `account`) may vary, but `expand_account` must be completed to generate the required data.

**Unresolved Cases:**  
- **Untested Possibility:** Could `source_rows` be generated via a different pathway (e.g., without expanding the account group)?  
- **Evidence-Ruled-Out Case:** The trajectory confirms that `source_rows` is not available in the starting stock and cannot be produced without `expand_account` in this context.  

**Alternative Explanations:**  
Other trajectories might involve different dependencies (e.g., if `source_rows` were preloaded or derived from a different operation). This skill is provisional and context-specific to the observed workflow.
