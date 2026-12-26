# Floor-Plan Model Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a `complete_model` deliverable requiring both `floor_slabs` and `walls_with_openings` from starting_stock containing `east_metric` and `source_sheets`.  

## Possible Strategies  
1. Calibrate missing fragments (e.g., `calibrate_west_sheet`)  
2. Stitch sheets (`stitch_sheets`) to assemble a unified plan (`assembled_plan`)  
3. Process wall axes, split intersections, and weld endpoints to form a wall network  
4. Trace rooms to define boundaries before constructing floor slabs  
5. Build wall footprints, extrude walls, resolve door positions, and cut openings  
6. Verify all required outputs are confirmed before final submission  

## Retrieved Lessons  
- **floor-plan-model-assembly-workflow**: Core sequence for complete models with doors and walls. Requires `floor_slabs` and `walls_with_openings` for publication.  
- **dependency-fp11-r09**: `walls_with_openings` depends on `extrude_walls` → `cut_openings`, and `resolve_door_positions` must precede `cut_openings`.  
- **dependency-fp11-r17**: `walls_with_openings` cannot be produced without `extrude_walls` and `resolve_door_positions`. Avoid redundant steps like `build_floor_slabs` unless required.  

## Execution Checklist  
1. **Inventory Check**: Confirm `east_metric` and `source_sheets` are in starting_stock.  
2. **Calibrate Fragments**: If `west_metric` is missing, run `calibrate_west_sheet`.  
3. **Stitch Sheets**: Use `stitch_sheets` to produce `assembled_plan` (if not already present).  
4. **Wall-Axis Processing**:  
   - Run `extract_wall_axes` → `split_intersections` → `weld_endpoints` to generate `wall_network`.  
5. **Room Boundaries**: Execute `trace_rooms` to produce `room_boundaries` (required for `build_floor_slabs`).  
6. **Floor Slabs**: Run `build_floor_slabs` to generate `floor_slabs`.  
7. **Wall Construction**:  
   - Run `build_wall_footprints` → `extrude_walls` to produce `wall_solids`.  
   - Execute `resolve_door_positions` to map openings to model coordinates.  
   - Run `cut_openings` to generate `walls_with_openings`.  
8. **Final Verification**:  
   - Confirm `floor_slabs` and `walls_with_openings` are in inventory.  
   - Use `inspect` to validate all required outputs.  
9. **Submission**: Call `publish` only when all deliverables are confirmed.  

## Cautions  
- Repeating operations (e.g., re-running `extrude_walls`) voids the candidate.  
- `resolve_door_positions` must precede `cut_openings` to avoid failed openings.  
- `build_floor_slabs` depends on `room_boundaries`—skip if not required by deliverable.  
- Monitor work_units to prevent premature exhaustion (12 units available).  
- Publication fails if `walls_with_openings` is missing, even if `floor_slabs` is present.  

Current observations and environment feedback always override this skill.