---
name: dependency-fp01-r13
description: |
  Skill: Door Position Resolution Dependency
---

### Skill: Door Position Resolution Dependency  
**Supported Rule:**  
To deliver `door_positions`, the tool `resolve_door_positions` must be executed **before** `publish`, as it generates the required output. This is inferred from the trajectory's failure to include this step, resulting in a missing artifact during submission.  

**Applicability:**  
This rule applies when the target deliverable requires `door_positions` and the inventory lacks it despite having intermediate outputs like `wall_network` or `assembled_plan`.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `resolve_door_positions` depend on other outputs (e.g., `wall_solids` or `split_axes`) not present in the starting stock?  
- **Evidence Rules Out:** The trajectory’s failure confirms that omitting `resolve_door_positions` directly causes a publication rejection, independent of other steps.  

**Trajectory Reference:**  
- **ID R13** shows `publish` was called without `door_positions`, leading to rejection.  
- **Observation:** Available outputs after Step 4 included `wall_network` but not `door_positions`, confirming the missing step.  

**Alternative Explanations:**  
- If `resolve_door_positions` were redundant (e.g., derivable from `assembled_plan`), the trajectory might have succeeded without it. However, the explicit requirement for `door_positions` in the work order rules this out.
