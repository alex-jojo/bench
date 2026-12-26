---
name: dependency-fp11-r16
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Sequential Dependency**: To produce `walls_with_openings`, the following steps must be executed in order:  
   - `build_wall_footprints` (to generate `wall_footprints`).  
   - `extrude_walls` (to create `wall_solids` from `wall_footprints`).  
   - `resolve_door_positions` (to determine `door_positions` for openings).  
   - `cut_openings` (to apply openings to `wall_solids` using `door_positions`).  
   **Applicability**: Valid when starting stock includes `assembled_plan`, `wall_network`, and `split_axes` (as in trajectory R16).  

2. **Publication Trigger**: `publish` can be invoked immediately after `cut_openings` completes, provided `walls_with_openings` is in the inventory.  

**Unresolved Cases**:  
- **Alternative Paths**: If `door_positions` are already available from prior steps (e.g., `split_intersections` or `trace_rooms`), `resolve_door_positions` may be skipped. However, this trajectory explicitly uses `resolve_door_positions`, so its necessity depends on initial inventory.  
- **Tool Redundancy**: `build_wall_footprints` and `extrude_walls` are critical here, but if `wall_solids` is already present in starting stock (as in some scenarios), these steps could be omitted.  

**Evidence Rules Out**:  
- Skipping `resolve_door_positions` when `door_positions` are not pre-existing.  
- Reordering `cut_openings` before `extrude_walls` (as this would lack `wall_solids`).  

**Caveat**: This workflow is provisional and applies to the specific conditions of trajectory R16. Other trajectories with different starting stocks may require adjustments.
