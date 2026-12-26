---
name: dependency-fp04-r17
description: |
  Provisional Skill: Wall Opening Preparation Workflow
---

### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rules:**  
- To produce `walls_with_openings`, the `cut_openings` tool must be executed **after** both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) are available.  
- `resolve_door_positions` is required to locate openings in model coordinates before cutting them into wall solids.  

**Applicability:**  
- This workflow applies when the deliverable requires walls with scheduled openings (e.g., `walls_with_openings`).  
- The trajectory **R17** confirms that skipping `resolve_door_positions` and `cut_openings` prevents submission, as `walls_with_openings` was absent from the inventory during `publish`.  

**Unresolved Cases:**  
- The evidence does not confirm whether `resolve_door_positions` depends on prior operations (e.g., `wall_network` or `room_boundaries`).  
- Alternative methods for deriving `door_positions` (e.g., from `assembled_plan` directly) remain untested.  

**Observations from R17:**  
- `extrude_walls` → `wall_solids` was completed, but `resolve_door_positions` was never invoked, leaving `door_positions` unavailable.  
- `cut_openings` was not executed, so `walls_with_openings` was never generated.  
- The attempt to `publish` failed because the required output was missing, despite completing steps like `trace_rooms` and `build_floor_slabs`.  

**Actionable Insight:**  
Always prioritize `resolve_door_positions` → `cut_openings` after `extrude_walls` when openings are required. Reordering steps like `trace_rooms` or `build_floor_slabs` cannot substitute for missing `door_positions`.
