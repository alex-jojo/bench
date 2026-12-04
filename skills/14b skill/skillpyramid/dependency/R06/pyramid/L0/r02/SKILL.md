---
name: dependency-r06-r02
description: |
  Provisional Skill: Period Expansion for Key Materialization
---

### Provisional Skill: Period Expansion for Key Materialization

**Supported Rule:**  
To materialize the period key on records (required output `period_expanded`), the `expand_period` tool must be applied to open the exposed period group. This was confirmed in trajectory **R02**, where `expand_period` (step 3) directly produced the required output, enabling successful publication.

**Applicability:**  
This rule applies when the deliverable explicitly requires `period_expanded` and the worksheet lacks it initially (as in R02's `initially_missing_outputs`). The operation is irreversible and consumes 1 work unit.

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_store` or `expand_account` indirectly enable period key materialization through dependencies? (Not ruled out here, as R02 also used `expand_account` but it was not critical for the required output.)  
- **Evidence-Ruled-Out:** Tools like `aggregate` or `map_lines` do not produce `period_expanded` and would not fulfill the deliverable directly (per tool descriptions).  

**Alternative Explanations Preserved:**  
If the worksheet already contains `period_expanded` via supplier inputs, no action is needed. However, in this case, the initial state lacked it, requiring explicit expansion.  

**Trajectory Reference:**  
- R02: `expand_period` (step 3) generated `period_expanded`, which was validated by the `publish` step (step 4).
