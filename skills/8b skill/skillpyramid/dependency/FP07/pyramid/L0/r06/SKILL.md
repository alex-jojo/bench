---
name: dependency-fp07-r06
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Sequential Dependency**: To produce `walls_with_openings`, the following steps must be executed in order:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings`.  
   - This sequence ensures wall axes are split and welded into a network, footprints are built, walls are extruded into solids, rooms are traced for door positioning, and openings are cut.  

2. **Inventory Completion**: The required output `walls_with_openings` is only achievable after all preceding steps (e.g., `door_positions`, `wall_solids`) are completed.  

**Observations**:  
- The trajectory confirms that each step’s output is added to the inventory, enabling subsequent processing (e.g., `split_axes` → `wall_network` → `wall_footprints` → `wall_solids`).  
- The final `publish` action succeeds only after `walls_with_openings` is in the inventory, validating the workflow.  

**Untested Possibility**:  
- Could steps like `trace_rooms` or `resolve_door_positions` be reordered without affecting the outcome? The evidence does not rule this out, but the observed success of the trajectory suggests this sequence is valid.  

**Resolving Cases**:  
- **Alternative**: If `trace_rooms` were omitted, `resolve_door_positions` might fail due to missing room boundaries.  
- **Rule Applicability**: The workflow applies to cases where wall openings depend on door positions derived from room traces and calibrated fragments.  

**Citation**: Trajectory `R06` (FP07) demonstrates this sequence achieving `walls_with_openings` with `task_success`: `true`.
