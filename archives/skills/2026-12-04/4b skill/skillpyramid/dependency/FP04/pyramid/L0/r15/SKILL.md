---
name: dependency-fp04-r15
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The workflow requires extruding walls, tracing rooms, and resolving door positions to prepare for floor slab delivery, but the final step of building floor slabs (`build_floor_slabs`) was omitted, leading to a publication rejection.  

**Observed Conditions:**  
- **Completed Operations:** `extrude_walls` (produced `wall_solids`), `trace_rooms` (produced `room_boundaries`), and `resolve_door_positions` (produced `door_positions`) were executed.  
- **Missing Output:** `floor_slabs` (required for submission) was not generated, as the `build_floor_slabs` tool was not called.  
- **Inventory:** Starting stock included `assembled_plan`, `metric_mosaic`, `wall_axes`, and other intermediate outputs, but `floor_slabs` was absent.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The sequence of `extrude_walls`, `trace_rooms`, and `resolve_door_positions` is valid and necessary for room-based floor slab preparation.  
- **Untested:** The assumption that `build_floor_slabs` is redundant or derivable from other steps (e.g., `wall_solids` or `room_boundaries`) is unverified. The evidence rules out this possibility because `floor_slabs` is explicitly required, and no tool in the trajectory produces it.  

**Alternative Explanations:**  
- The rejection could result from a missing tool (`build_floor_slabs`) rather than an error in prior steps.  
- The `publish` tool was misapplied if `floor_slabs` was not explicitly generated, even if other outputs were complete.  

**Applicability:**  
The skill applies to workflows where floor slabs depend on wall structures and room boundaries but require a final step to generate the output. The missing `build_floor_slabs` tool must be explicitly called to resolve the task.
