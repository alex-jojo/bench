---
name: dependency-fp04-r16
description: |
  Skill: Sequential Processing for Complete Model Assembly
---

### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Dependent Order:**  
   - `build_floor_slabs` and `build_wall_footprints` must precede `extrude_walls` (wall solids require footprints).  
   - `resolve_door_positions` must occur before `cut_openings` (door positions define openings).  
   - `extrude_walls` and `resolve_door_positions` are prerequisites for `cut_openings` (walls_with_openings).  
   - All intermediate outputs (e.g., `wall_network`, `split_axes`, `room_boundaries`) from starting_stock are reusable but not directly required for the final deliverable.  

2. **Publication Condition:**  
   - `publish` requires `walls_with_openings`, `floor_slabs`, and `assembled_plan` (from starting_stock) to be present.  

**Applicability:**  
This sequence works for trajectories where starting_stock includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`.  

**Unresolved Cases:**  
- Alternative orders (e.g., `extrude_walls` before `build_wall_footprints`) may fail due to missing inputs.  
- If `walls_with_openings` is missing, `publish` cannot proceed.  

**Evidence:**  
Trajectory R16 (FP04) successfully completes the task by following this sequence, validated by incremental `process_score` increases and final `task_success`.  

**Excluded Possibilities:**  
- Reusing `wall_footprints` after `extrude_walls` is invalid (tool single-use).  
- Skipping `resolve_door_positions` would prevent `cut_openings` (observed in R16’s step 4).
