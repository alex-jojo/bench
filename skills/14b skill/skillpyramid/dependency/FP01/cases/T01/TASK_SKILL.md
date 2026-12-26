# Floor-Plan Model Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate a complete floor-plan model (`complete_model`) by integrating plan preparation workflows with floor/wall construction and door opening placement  

## Possible Strategies  
1. Reuse plan preparation workflow to generate foundational plan data (assembled_plan, split_axes, wall_network, room_boundaries)  
2. Construct room floor slabs using `build_floor_slabs`  
3. Generate wall footprints with `build_wall_footprints` → extrude walls with `extrude_walls` → locate door positions with `resolve_door_positions` → cut openings with `cut_openings`  
4. Validate final inventory state before publishing  

## Retrieved Lessons  
- **Assemble Complete Floor-Plan Model** (dependency-fp01-r08):  
  - `complete_model` requires both `floor_slabs` and `walls_with_openings`  
  - `resolve_door_positions` must precede `cut_openings`  
- **Room Floor Slab Workflow** (dependency-fp01-r02):  
  - `floor_slabs` depends on `room_boundaries` from plan preparation  
- **Model completion with plan preparation reuse** (dependency-fp01-r10):  
  - Plan preparation must execute first to provide `room_boundaries` for `build_floor_slabs`  
- **Wall model construction with openings** (dependency-fp01-r17):  
  - `build_wall_footprints` is required before `extrude_walls`  

## Execution Checklist  
1. Confirm plan preparation completeness:  
   - `assembled_plan` (via `stitch_sheets`)  
   - `split_axes` (via `split_intersections`)  
   - `wall_network` (via `weld_endpoints`)  
   - `room_boundaries` (via `trace_rooms`)  
2. Execute `build_floor_slabs` to generate `floor_slabs`  
3. Execute `build_wall_footprints` to generate `wall_footprints`  
4. Execute `extrude_walls` to generate `wall_solids`  
5. Execute `resolve_door_positions` to generate `door_positions`  
6. Execute `cut_openings` using `door_positions` and `wall_solids` to produce `walls_with_openings`  
7. Use `publish` only when both `floor_slabs` and `walls_with_openings` are confirmed in inventory  

## Cautions  
- Avoid repeating `calibrate_east_sheet`/`calibrate_west_sheet` if `source_sheets` have already been processed  
- Ensure `stitch_sheets` completes before wall construction  
- Verify `door_positions` precedes `cut_openings`  
- Monitor `work_units` to prevent premature processing exhaustion  
- Do not reuse this skill if `complete_model` has already been generated  

Current observations and environment feedback always override this skill.