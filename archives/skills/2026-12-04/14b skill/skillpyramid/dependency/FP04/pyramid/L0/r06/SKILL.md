---
name: dependency-fp04-r06
description: |
  Provisional Skill: Resolve Door Positions After Wall Network Construction
---

### Provisional Skill: Resolve Door Positions After Wall Network Construction

**Supported Rules:**
- The `resolve_door_positions` tool is required to generate the `door_positions` output, which is necessary for publication. This was not executed in trajectory R06, leading to publication rejection despite completing wall-related operations.

**Applicability:**
- When the target deliverable requires `door_positions`, ensure `resolve_door_positions` is called **after** constructing the `wall_network` (via `weld_endpoints`) and having `assembled_plan`/`wall_axes` available. These prerequisites were met in R06 but failed to trigger the critical `resolve_door_positions` step.

**Unresolved Cases:**
- **Untested possibility:** Does `resolve_door_positions` require additional inputs (e.g., `wall_solids` or `room_boundaries`) not present in R06’s starting stock?  
- **Evidence rules out:** The failure in R06 confirms that `build_wall_footprints` and `weld_endpoints` alone are insufficient to satisfy the `door_positions` dependency.  

**Cited Trajectory:**  
- R06: `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `publish` (rejected). Missing `resolve_door_positions` step.
