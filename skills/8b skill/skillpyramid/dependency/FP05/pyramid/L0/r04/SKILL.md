---
name: dependency-fp05-r04
description: |
  Skill: **Cut Openings After Door Position Resolution**
---

### Skill: **Cut Openings After Door Position Resolution**  
**Supported Rule**: To achieve the deliverable `walls_with_openings`, the step `cut_openings` must be executed **after** `resolve_door_positions` and before submission.  
**Applicability**: This rule applies when the inventory contains `door_positions` (from `resolve_door_positions`) but lacks `walls_with_openings`.  
**Unresolved Case**: If `cut_openings` is skipped, publication fails (as seen in trajectory R04). However, other steps (e.g., `trace_rooms`, `build_floor_slabs`) may be irrelevant to the required output.  
**Citation**: Trajectory R04’s failed publication confirms that `walls_with_openings` was absent, ruling out the possibility of completing the task without this step.  

**Alternative Explanation**: The absence of `walls_with_openings` might also stem from missing prerequisites (e.g., unprocessed wall solids), but the trajectory’s starting stock includes `wall_network` and `split_axes`, which are dependencies for `cut_openings`. Thus, the failure is attributable to omitting `cut_openings`.
