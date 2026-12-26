# Cut Scheduled Wall Openings  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate wall solids from an assembled plan, resolve door positions, and cut scheduled openings to deliver `walls_with_openings`.  

## Possible Strategies  
Follow the sequence:  
1. **Extrude walls** from `wall_footprints` to generate `wall_solids` (required input for cutting).  
2. **Resolve door positions** in model coordinates using `resolve_door_positions`.  
3. **Cut openings** in `wall_solids` with `cut_openings` to produce `walls_with_openings`.  
4. **Publish** when `walls_with_openings` is confirmed in inventory.  

## Retrieved Lessons  
- **assemble-complete-floor-plan-model**: Wall geometry processing (e.g., `extrude_walls`) must precede opening operations.  
- **dependency-fp08-r04**: `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to deliver `walls_with_openings`.  
- **dependency-fp08-r19**: `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  

## Execution Checklist  
1. Confirm `wall_footprints` is in inventory (from starting_stock or prior processing).  
2. Use `extrude_walls` to generate `wall_solids` (input: `wall_footprints`).  
3. Use `resolve_door_positions` to locate openings (input: `assembled_plan`).  
4. Use `cut_openings` to produce `walls_with_openings` (inputs: `wall_solids`, `door_positions`).  
5. Verify `walls_with_openings` is in `available_outputs`.  
6. Use `publish` to submit the deliverable.  

## Cautions  
- Repeating `extrude_walls` or `cut_openings` voids the candidate.  
- `resolve_door_positions` must occur after `extrude_walls` (door positions depend on wall solids).  
- Avoid using `trace_rooms` or `build_floor_slabs` unless required for alignment (not needed here).  
- If `wall_solids` is missing, `cut_openings` will fail irreversibly.  

Current observations and environment feedback always override this skill.