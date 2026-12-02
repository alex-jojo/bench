---
name: dependency-fp10-r07
description: |
  Skill: Resolve Door Positions via `resolve_door_positions`
---

### Skill: Resolve Door Positions via `resolve_door_positions`  
**Supported Rule**: To deliver the required output `door_positions`, the tool `resolve_door_positions` must be executed **before** `publish`. This step locates scheduled openings in model coordinates, which is explicitly required by the work order's target.  

**Observations**:  
- The trajectory **R07** failed at `publish` because `door_positions` was absent from the inventory.  
- The steps executed (`split_intersections`, `weld_endpoints`, `trace_rooms`, `build_floor_slabs`) do not produce `door_positions`.  
- The tool `resolve_door_positions` (which generates `door_positions`) was **not called** in the sequence.  

**Untested Possibility**:  
- Could `door_positions` be derived from an alternative output (e.g., `walls_with_openings`)?  
  - **Evidence Rules Out**: `walls_with_openings` requires `cut_openings` (not in the trajectory), and the work order’s starting stock does not include it.  

**Applicability**:  
- This rule applies when the target deliverable explicitly requires `door_positions` (as in this instance).  
- **Unresolved Case**: If `resolve_door_positions` depends on unlisted inputs (e.g., `door_schedules`), further steps may be needed.  

**Citation**: Trajectory `R07` (outcome: `publication_rejected`) confirms the necessity of `resolve_door_positions` for success.
