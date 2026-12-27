# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with room floors and walls, incorporating all scheduled door openings using existing outputs and minimal processing steps.

## Possible Strategies
1. Apply door openings to walls using pre-existing `door_positions` and `wall_solids` to generate `walls_with_openings`.
2. Finalize wall structure by building floor slabs from `room_boundaries`.
3. Calibrate the assembled drawing to ensure metric alignment.
4. Publish the complete model once all required artifacts are confirmed.

## Retrieved Lessons
- **resolve-door-positions**: Ensure door openings are accurately mapped to model coordinates using `wall_axes` and `room_boundaries`.
- **floor-plan-model-construction**: Follow sequential dependencies (wall axes → wall network → room boundaries → floor slabs) to maintain spatial integrity.
- **floor-plan-model-orchestration**: Coordinate fragment assembly, wall/room relationships, and final validation to meet publication criteria.

## Execution Checklist
1. **Apply Door Openings**  
   - Use `cut_openings` with `door_positions` (from starting stock) and `wall_solids` (from starting stock) to generate `walls_with_openings`.  
   - Confirm `walls_with_openings` is in `available_outputs`.

2. **Build Floor Slabs**  
   - Use `build_floor_slabs` with `room_boundaries` (from starting stock) to generate `floor_slabs`.  
   - Confirm `floor_slabs` is in `available_outputs`.

3. **Calibrate Assembled Drawing**  
   - Use `calibrate_mosaic` to finalize the `assembled_plan` (from starting stock).  
   - Confirm `metric_mosaic` is in `available_outputs`.

4. **Publish Complete Model**  
   - Use `publish` only when `walls_with_openings`, `floor_slabs`, `assembled_plan`, and `door_positions` are all confirmed in `available_outputs`.

## Cautions
- **Single-Use Processing**: Do not repeat steps like `cut_openings` or `build_floor_slabs` once completed.  
- **Resource Constraints**: Track work units and calls to avoid exceeding limits.  
- **Publication Requirements**: All artifacts (`walls_with_openings`, `floor_slabs`, `assembled_plan`, `door_positions`) must be confirmed in `available_outputs` before publishing.  
- **Dependency Order**: Ensure `wall_axes` → `wall_network` → `room_boundaries` are fully processed before building floors.  

Current observations and environment feedback always override this skill.