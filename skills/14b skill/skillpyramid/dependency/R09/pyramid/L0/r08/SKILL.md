---
name: dependency-r09-r08
description: |
  Provisional Skill: Account Expansion for Source Rows
---

### Provisional Skill: Account Expansion for Source Rows

**Supported Rule:**  
When the deliverable requires `source_rows` (original postings with period, store, source account, and signed amount), expanding the account group via `expand_account` is necessary to generate this output. This was confirmed in trajectory **R08**, where `source_rows` appeared in `available_outputs` *after* `expand_account` was executed (Step 3), enabling immediate publication (Step 4).

**Applicability:**  
This rule applies when:  
- The target deliverable explicitly requires `source_rows`.  
- The initial `available_outputs` lack `source_rows` but include prerequisites like `account_index` and `dictionary_attached` (as in R08).  

**Unresolved Cases:**  
- Whether `source_rows` could be generated through alternative paths (e.g., combining `expand_store` + `expand_period` + other operations) remains untested. The evidence here only confirms that `expand_account` is sufficient, not necessarily the only method.  
- The interplay between `expand_store`/`expand_period` and `expand_account` (e.g., whether they must be executed in a specific order) is not fully clarified, though R08 succeeded with `expand_store` → `expand_period` → `expand_account`.

**Cited Evidence:**  
- Trajectory **R08**: `expand_account` produced `source_rows` (observed in Step 3's `available_outputs`).  
- Publication succeeded immediately after `expand_account` (Step 4), confirming `source_rows` met the deliverable.  

**Alternative Explanations Preserved:**  
- Other trajectories might require additional steps (e.g., `map_lines` or `aggregate`) to generate `source_rows`, depending on the worksheet structure.  
- The necessity of `expand_store`/`expand_period` prior to `expand_account` in this case may be coincidental or tied to the specific worksheet configuration.
