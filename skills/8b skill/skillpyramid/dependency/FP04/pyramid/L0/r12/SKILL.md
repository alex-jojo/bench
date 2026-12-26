---
name: dependency-fp04-r12
description: |
  Provisional Skill: Floor-Plan Model Completion Sequence
---

### Provisional Skill: Floor-Plan Model Completion Sequence  
**Supported Rules:**  
1. **Dependency Order:**  
   - `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`.  
   - Each step requires the output of the prior step (e.g., `wall_solids` from `extrude_walls` enables `trace_rooms`).  

2. **Publication Requirements:**  
   - `publish` requires all intermediate outputs: `walls_with_openings`, `floor_slabs`, `room_boundaries`, and `assembled_plan` (from starting_stock).  

**Observations from Trajectory R12:**  
- The sequence incrementally builds the model, with each step adding one required output (e.g., `wall_solids` in step 2, `room_boundaries` in step 3).  
- The final `publish` step succeeds only after all artifacts are present, validated by the `process_score` reaching 1.0.  

**Unresolved Cases:**  
- Alternative orders (e.g., `stitch_sheets` before `build_wall_footprints`) are not tested here.  
- The role of `calibrate_east_sheet`/`calibrate_west_sheet` in the starting_stock is untested but not ruled out.  

**Applicability:**  
This sequence works for trajectories with starting_stock including `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`.  

**Citation:** Trajectory R12 (steps 1–7) demonstrates this workflow, with `process_score` confirming valid operations.
