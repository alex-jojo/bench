# Floor-Plan Model Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Architectural modeling to deliver `complete_model` containing room floors and walls with all scheduled door openings, leveraging pre-assembled plans and source sheets.  

## Possible Strategies  
1. Reuse wall network and door position preparation to establish foundational geometry  
2. Sequence wall operations (extrusion → cutting) after resolving door placements  
3. Construct floor slabs after confirming room boundaries  
4. Finalize with publication only when all required artifacts are confirmed  

## Retrieved Lessons  
- **wall-network-and-door-position-preparation**: Establishes connected wall structures and model-coordinate door placements as prerequisites for subsequent operations  
- **dependency-fp10-r17**: Demonstrates integration of wall openings with prepared network (extrude → cut sequence)  
- **dependency-fp10-r19**: Shows model assembly workflow using pre-prepared wall networks and door positions  

## Execution Checklist  
1. **Verify prerequisites**: Confirm `assembled_plan` and `wall_axes` are available from starting_stock  
2. **Prepare wall network**:  
   - [reuse skill: wall-network-and-door-position-preparation]  
   - Ensure `wall_network` and `door_positions` are in confirmed inventory  
3. **Generate wall geometry**:  
   - Use `extrude_walls` to create full-height wall solids from `wall_network`  
4. **Cut scheduled openings**:  
   - Use `cut_openings` with `door_positions` to produce `walls_with_openings`  
5. **Construct floor slabs**:  
   - Use `build_floor_slabs` after confirming room boundaries (via `trace_rooms` if needed)  
6. **Final verification**:  
   - Use `inspect` to confirm presence of `floor_slabs` and `walls_with_openings` in inventory  
7. **Publish model**:  
   - Use `publish` only when all required outputs are confirmed  

## Cautions  
- Avoid redundant calibration steps if `assembled_plan` is already validated  
- Ensure `door_positions` are resolved before cutting wall openings  
- Do not repeat single-use operations (e.g., re-running `build_floor_slabs`)  
- Confirm sufficient work_units (12 available) for all required operations  
- Publication fails if either `floor_slabs` or `walls_with_openings` is missing  

Current observations and environment feedback always override this skill.