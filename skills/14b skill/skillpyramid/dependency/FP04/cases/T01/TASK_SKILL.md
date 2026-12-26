# Floor-Plan Model Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Architectural modeling to deliver a complete floor-plan model with room floors and walls containing scheduled door openings.  

## Possible Strategies  
1. Build floor slabs first to establish the base structure.  
2. Construct wall footprints and extrude walls to generate solids.  
3. Resolve door positions in model coordinates using wall solids.  
4. Cut openings in walls using resolved door positions.  
5. Stitch and calibrate drawing fragments to finalize the model.  
6. Verify all required outputs are present before submission.  

## Retrieved Lessons  
- **dependency-fp04-r14**: Door position resolution (`resolve_door_positions`) is mandatory before cutting openings (`cut_openings`).  
- **dependency-fp04-r05**: `resolve_door_positions` must occur after wall solids (`wall_solids`) are generated.  
- **dependency-fp04-r16**: Floor slabs (`build_floor_slabs`) must precede wall operations. Calibration (`stitch_sheets`, `calibrate_mosaic`) ensures assembled components meet requirements.  

## Execution Checklist  
1. **Inspect starting_stock** for existing `floor_slabs`, `wall_solids`, `door_positions`, or `assembled_plan`.  
2. **Build floor slabs** if missing:  
   - Use `build_floor_slabs` (requires no inputs, produces `floor_slabs`).  
3. **Construct walls**:  
   - Use `build_wall_footprints` (produces `wall_footprints`).  
   - Use `extrude_walls` (requires `wall_footprints`, produces `wall_solids`).  
4. **Resolve door positions**:  
   - Use `resolve_door_positions` (requires `wall_solids`, produces `door_positions`).  
5. **Cut openings**:  
   - Use `cut_openings` (requires `wall_solids` and `door_positions`, produces `walls_with_openings`).  
6. **Assemble and calibrate**:  
   - Use `stitch_sheets` (requires `source_sheets`, produces `assembled_plan`).  
   - Use `calibrate_mosaic` (requires `assembled_plan`, produces `metric_mosaic`).  
7. **Verify inventory**: Confirm `floor_slabs`, `walls_with_openings`, and `metric_mosaic` are present.  
8. **Publish**: Use `publish` tool only when all required outputs are confirmed.  

## Cautions  
- Repeating completed operations (e.g., `build_wall_footprints` if `wall_solids` already exists) voids the work order.  
- `cut_openings` must not be executed without both `wall_solids` and `door_positions`.  
- Calibration steps (`stitch_sheets`, `calibrate_mosaic`) are required for deliverable acceptance.  
- Always inspect `available_outputs` before proceeding to avoid redundant or invalid actions.  

Current observations and environment feedback always override this skill.