# Floor-Plan Model Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a complete architectural model with room floors, wall structures, and scheduled door openings from preprocessed components  

## Possible Strategies  
1. Use existing `assembled_plan` and `room_boundaries` to build floor slabs  
2. Extrude `wall_network` into full-height solids  
3. Apply `door_positions` to cut openings in walls  
4. Verify all components through inspection  
5. Publish when all required outputs are complete  

## Retrieved Lessons  
- **floor-plan-model-assembly-workflow**: Demonstrates sequential assembly of architectural components using preprocessed metrics and network data  
- **dependency-fp11-r09**: Shows integration of door positions with wall footprints during model construction  
- **dependency-fp11-r18**: Emphasizes validation of room boundaries and wall network connectivity before final output  

## Execution Checklist  
1. [Inspect] Confirm starting_stock contains `assembled_plan`, `door_positions`, `room_boundaries`, `wall_network`  
2. [Build] Execute `build_floor_slabs` using `room_boundaries`  
3. [Extrude] Run `extrude_walls` on `wall_network` to create `wall_solids`  
4. [Cut] Apply `cut_openings` using `door_positions` on `wall_solids`  
5. [Verify] Use `inspect` to confirm presence of `floor_slabs` and `walls_with_openings`  
6. [Publish] Execute `publish` when all required outputs are confirmed  

## Cautions  
- Do not reprocess completed operations listed in `episode_completed_operations`  
- Ensure `wall_network` is fully connected before extrusion  
- Verify `door_positions` align with `wall_solids` geometry  
- Maintain work_units budget while processing  
- Only publish when `complete_model` requirements are fully satisfied  

Current observations and environment feedback always override this skill.