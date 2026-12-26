---
name: dependency-fp05-r15
description: |
  Provisional Skill: Door Position Resolution Dependency
---

### Provisional Skill: Door Position Resolution Dependency

**Supported Rule**:  
To deliver the required `door_positions` output for the task, the `resolve_door_positions` tool must be executed **after** establishing a coherent wall network (`wall_network`) and prior to publication. This step is critical for locating openings in model coordinates.

**Applicability**:  
This rule applies when the target deliverable requires `door_positions`, and the inventory includes `wall_network` (or its prerequisites like `wall_solids`/`wall_axes`). The trajectory demonstrates that omitting `resolve_door_positions` leads to a publication rejection, as the required output is absent.

**Unresolved Cases**:  
- The trajectory does not test whether `resolve_door_positions` could be executed earlier in the sequence (e.g., after `split_intersections` but before `weld_endpoints`).  
- It is unclear if `door_positions` could be derived from alternative outputs like `walls_with_openings` (if available), though this is not tested here.  

**Evidence**:  
- Trajectory **R15** fails at `publish` due to absence of `door_positions` in the inventory.  
- The available outputs after step 3 include `wall_network` but not `door_positions`, confirming the missing step.  
- The `resolve_door_positions` tool is explicitly listed as a valid processor for generating `door_positions`, but it was not executed in the sequence.  

**Alternative Explanations**:  
- If `walls_with_openings` were present (via `cut_openings`), it might obviate the need for `resolve_door_positions`, but this is not observed in the inventory.  
- The failure could also stem from incomplete prerequisites for `resolve_door_positions` (e.g., missing calibration steps like `calibrate_mosaic`).  

**Actionable Insight**:  
Future workflows must explicitly include `resolve_door_positions` when `door_positions` is required, ensuring it runs after wall network formation and before submission.
