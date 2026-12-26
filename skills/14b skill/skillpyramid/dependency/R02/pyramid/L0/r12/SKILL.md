---
name: dependency-r02-r12
description: |
  Provisional Skill: **Indexing Requires Dictionary Attachment**
---

### Provisional Skill: **Indexing Requires Dictionary Attachment**

**Supported Rule:**  
To execute `index_accounts` successfully, the `dictionary_attached` output must be present. This is inferred from the failure in trajectory **R12**, where `index_accounts` was attempted after `expand_account` but without first calling `load_dictionary`. The irreversible failure at step 4 confirms that the prerequisite `dictionary_attached` was missing.

**Applicability:**  
- **Required Prerequisite:** `load_dictionary` must be executed before `index_accounts`.  
- **Observations:** In R12, `source_rows` became available after `expand_account`, but the absence of `dictionary_attached` (which `load_dictionary` produces) caused `index_accounts` to void the candidate.  
- **Unresolved Cases:** Whether `source_rows` alone is sufficient for `index_accounts` (without `dictionary_attached`) remains untested in this trajectory.

**Alternative Explanations:**  
- The failure might also depend on other untested prerequisites (e.g., `period_expanded` or `store_expanded`), but the evidence directly rules out `index_accounts` without `dictionary_attached`.  

**Actionable Insight:**  
For tasks requiring `account_index`, prioritize `load_dictionary` immediately after account expansion to satisfy `index_accounts` dependencies.
