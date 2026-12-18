---
name: dependency-fp06-r16
description: |
  Provisional Skill: Completing a Floor-Plan Model
---

### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Extrude walls first** to generate `wall_solids` (required for subsequent operations like `cut_openings`).  
   - Observations from trajectory R16 confirm that `extrude_walls` (step 1) produces `wall_solids`, which is a prerequisite for `cut_openings` (step 3).  
   - **Ruled out**: Skipping `extrude_walls` would leave no wall solids to cut openings into.  

2. **Resolve door positions** before cutting openings.  
   - `resolve_door_positions` (step 2) produces `door_positions`, which are used by `cut_openings` (step 3) to create `walls_with_openings`.  
   - **Ruled out**: Cutting openings without resolved door positions would result in unaligned openings.  

3. **Trace rooms** after walls with openings are created.  
   - `trace_rooms` (step 4) generates `room_boundaries`, which are needed for `build_floor_slabs` (step 5) to define floor slab extents.  
   - **Untested possibility**: Could `trace_rooms` be done earlier? The trajectory shows it is performed after `walls_with_openings`, but alternative workflows might exist if room boundaries are inferred from other data.  

4. **Build floor slabs** last to finalize the model.  
   - `build_floor_slabs` (step 5) produces `floor_slabs`, which, along with `walls_with_openings`, completes the `complete_model` deliverable.  
   - **Ruled out**: Building floor slabs before walls would risk misalignment with openings.  

**Unresolved Cases:**  
- The sequence of `split_intersections` or `weld_endpoints` (from starting_stock) is not explicitly tested in this trajectory. While these tools are in the inventory, their absence from the steps does not invalidate their potential use in alternative workflows.  
- The role of `calibrate_east_sheet`/`calibrate_west_sheet` (from starting_stock) is untested here, as the trajectory relies on `assembled_plan` and `metric_mosaic` directly.  

**Applicability:** This skill applies to instances where the starting_stock includes `assembled_plan`, `metric_mosaic`, `wall_footprints`, and `wall_network`, and the target deliverable requires walls with openings and floor slabs.  
**Caveat:** The trajectory does not test all permutations (e.g., reordering `trace_rooms` or omitting `split_intersections`), so alternative paths may exist.
