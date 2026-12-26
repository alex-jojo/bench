---
name: dependency-fp03-r05
description: |
  Provisional Skill: Wall Opening Preparation Workflow
---

### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rule:**  
To deliver `walls_with_openings`, **extrude_walls** must be executed first to generate `wall_solids` from `wall_footprints` (observed in trajectory R05). This is followed by **resolve_door_positions** to locate openings, then **cut_openings** to finalize the output. Submission via **publish** is valid only when `walls_with_openings` is confirmed in inventory.

**Applicability:**  
- **Required dependencies**: `wall_footprints` (starting_stock) → `extrude_walls` → `wall_solids` → `resolve_door_positions` → `cut_openings` → `walls_with_openings`.  
- **Irrelevant steps**: `trace_rooms` and `split_intersections` (not required for this deliverable, though they may be used in other workflows).  

**Unresolved Cases:**  
- **Untested possibility**: Could `wall_network` (from starting_stock) bypass `extrude_walls`? Evidence does not rule this out, but trajectory R05 explicitly used `extrude_walls`, implying it may be mandatory for this task.  
- **Evidence rules out**: Reusing `wall_footprints` directly without `extrude_walls` (as `walls_with_openings` requires 3D solids, not 2D footprints).  

**Trajectory Reference:**  
- R05: `extrude_walls` (step 1) → `resolve_door_positions` (step 3) → `cut_openings` (step 4) successfully produced `walls_with_openings`.  

**Alternative Explanations Preserved:**  
- Other workflows may use `stitch_sheets` or `calibrate_mosaic` if deliverables require metric alignment, but these were not needed here.

[reuse skill: trace-rooms-for-room-boundaries | when: room boundary generation | provides: room_boundaries]
