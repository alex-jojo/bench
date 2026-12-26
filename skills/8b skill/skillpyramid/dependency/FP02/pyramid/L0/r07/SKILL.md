---
name: dependency-fp02-r07
description: |
  Provisional Skill: **Door Position Resolution Dependency**
---

### Provisional Skill: **Door Position Resolution Dependency**

**Supported Rule**:  
To deliver the required output `door_positions`, the step `resolve_door_positions` must be executed **before** the `publish` action. This step is critical for locating openings in model coordinates and is not derivable from other operations.

**Applicability**:  
This rule applies when the target deliverable explicitly requires `door_positions` (e.g., a "Door-position table" work order) and the starting inventory lacks this output. The trajectory demonstrates that omitting `resolve_door_positions` leads to publication rejection, as the required artifact is absent.

**Observations**:  
- **Trajectory R07** failed because `door_positions` was never generated. The steps executed (`split_intersections`, `weld_endpoints`, `build_wall_footprints`) do not produce this output.  
- The `publish` action in step 4 was invalid due to missing `door_positions`, confirmed by the `publication_rejected` status.  
- The starting inventory included `wall_axes` but not `door_positions`, and no tool in the chain generates it except `resolve_door_positions`.

**Unresolved Cases**:  
- **Alternative Paths**: Could `door_positions` be inferred from other outputs (e.g., `walls_with_openings`)? The tools list explicitly ties `door_positions` to `resolve_door_positions`, ruling out this possibility.  
- **Missing Dependencies**: If `resolve_door_positions` requires inputs not present in the starting stock (e.g., `wall_solids` or `room_boundaries`), this step might be blocked. However, the trajectory does not indicate such a failure.  

**Caveat**:  
A single failure (R07) does not establish a universal rule. For example, if `resolve_door_positions` were already satisfied by prior steps in another trajectory, this rule might not apply. Always verify input availability for `resolve_door_positions` before execution.  

**Citation**:  
- Trajectory ID: `R07` (failed publication due to missing `door_positions`).  
- Observations: `available_outputs` never included `door_positions`; `publish` was attempted without it.
