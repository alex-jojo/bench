# Complete Model Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Architectural-modeling task to deliver a `complete_model` requiring room floors (`floor_slabs`) and walls with all scheduled door openings (`walls_with_openings`).  

## Possible Strategies  
1. **Calibrate and stitch** source fragments (`calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`) to assemble a unified plan.  
2. **Extract and process wall axes** (`extract_wall_axes`, `split_intersections`, `weld_endpoints`) to form a connected wall network.  
3. **Trace rooms** (`trace_rooms`) to define boundaries for floor slabs.  
4. **Generate structural elements**:  
   - Build floor slabs (`build_floor_slabs`) using `room_boundaries`.  
   - Build wall footprints (`build_wall_footprints`) or derive from `wall_network`.  
   - Extrude walls (`extrude_walls`) to create 3D solids.  
5. **Position and cut openings**:  
   - Resolve door positions (`resolve_door_positions`) → `cut_openings` to produce `walls_with_openings`.  
6. **Publish** only when both `floor_slabs` and `walls_with_openings` are confirmed.  

## Retrieved Lessons  
- **Wall processing sequence** (`wall-component-assembly-sequence`): `extrude_walls` must precede `cut_openings`, and `resolve_door_positions` must be executed after wall geometry is finalized.  
- **Complete model requirements** (`dependency-fp10-r04`): Both `floor_slabs` and `walls_with_openings` are required for submission.  
- **Cut openings after extrusion** (`dependency-fp10-r17`): Omitting `cut_openings` after `extrude_walls` invalidates the deliverable.  
- **Floor-plan workflow** (`dependency-fp10-r10`): `trace_rooms` should precede floor/wall construction to define boundaries.  

## Execution Checklist  
1. **Calibrate and stitch fragments**:  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
   - Apply `stitch_sheets` to generate `assembled_plan`.  

2. **Process wall axes**:  
   - Run `extract_wall_axes` → `split_intersections` → `weld_endpoints` to produce `wall_network`.  

3. **Trace rooms**:  
   - Execute `trace_rooms` to confirm `room_boundaries` (required for `build_floor_slabs`).  

4. **Construct floors**:  
   - Use `build_floor_slabs` to generate `floor_slabs`.  

5. **Generate walls**:  
   - Use `build_wall_footprints` or derive from `wall_network`.  
   - Apply `extrude_walls` to produce `wall_solids`.  

6. **Position and cut openings**:  
   - Run `resolve_door_positions` to get `door_positions`.  
   - Execute `cut_openings` to generate `walls_with_openings`.  

7. **Final validation**:  
   - Confirm `floor_slabs` and `walls_with_openings` are in inventory.  
   - Use `publish` to submit the `complete_model`.  

## Cautions  
- **Avoid redundant operations**: Repeating completed steps (e.g., `stitch_sheets` if `assembled_plan` already exists) voids the candidate.  
- **Strict ordering**: `extrude_walls` must precede `cut_openings`; `resolve_door_positions` must follow wall geometry finalization.  
- **Dependency checks**: Ensure `room_boundaries` are confirmed before `build_floor_slabs` and `wall_network` before `extrude_walls`.  
- **Work unit efficiency**: Use only 12 work units; prioritize critical steps like `cut_openings` and `build_floor_slabs`.  

Current observations and environment feedback always override this skill.