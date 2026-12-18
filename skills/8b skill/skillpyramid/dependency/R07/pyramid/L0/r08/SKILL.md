---
name: dependency-r07-r08
description: |
  Provisional Skill: Unlocking Source Rows via Group Expansions
---

### Provisional Skill: Unlocking Source Rows via Group Expansions

**Supported Rule**:  
When the required output is `source_rows`, expanding the outermost groups (`period`, `account`, `store`) in sequence (before publication) ensures the `source_rows` becomes available. This sequence unlocks the necessary data structure to meet the deliverable.

**Applicability**:  
Valid for cases where `source_rows` is a required output and the initial `starting_stock` includes `base_worksheet`, `account_index`, and `dictionary_attached`. The trajectory demonstrates that expanding `period`, `account`, and `store` groups directly enables `source_rows` without needing `map_lines` or `aggregate`.

**Unresolved Cases**:  
- **Alternative Explanation**: The `source_rows` might already exist in the `base_worksheet` but remain inaccessible until group expansions are applied. This is not explicitly confirmed by the tool descriptions.  
- **Edge Cases**: If `source_rows` requires mapping or aggregation (e.g., in other trajectories), this rule would not apply. The current example does not establish a universal dependency on group expansions for all scenarios.

**Cited Evidence**:  
Trajectory **R08** (synthetic) shows that expanding `period`, `account`, and `store` (steps 1–3) unlocks `source_rows` (step 3), enabling successful publication (step 4) with minimal calls. The evidence rules out the need for `map_lines` or `aggregate` in this case.  

**Reserve**:  
This rule is provisional and applies only to the observed conditions. Other workflows may require additional steps.
