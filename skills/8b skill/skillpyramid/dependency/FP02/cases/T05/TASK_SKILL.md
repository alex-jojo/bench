# Wall Openings Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Standardize the creation of walls with openings through a validated sequence of operations to achieve the required deliverable `walls_with_openings`.

## Possible Strategies
1. **Sequential Processing**: Execute operations in the order: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
2. **Reuse Prerequisites**: Leverage existing `split_axes`, `wall_axes`, and `assembled_plan` from starting_stock to avoid redundant processing.  
3. **Validation Checks**: Use `inspect` to confirm intermediate outputs (e.g., `wall_solids`, `door_positions`) before proceeding.

## Retrieved Lessons
- **wall-openings-preparation**: The sequence `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`, and `publish` is critical for achieving `walls_with_openings`.  
- **dependency-fp02-r04**: Explicitly execute `extrude_walls` and `cut_openings` to satisfy publication requirements.  
- **dependency-fp02-r09**: Ensure `resolve_door_positions` depends on `split_axes` and `wall_axes` for accurate opening placement.  

## Execution Checklist
1. **Confirm Inputs**:  
   - `split_axes` and `wall_axes` (from starting_stock) are available for door position resolution.  
   - `assembled_plan` and `metric_mosaic` (from starting_stock) are used for calibration alignment.  
2. **Build Wall Footprints**:  
   - Use `build_wall_footprints` to generate `wall_footprints` (required for `extrude_walls`).  
3. **Extrude Walls**:  
   - Run `extrude_walls` on `wall_footprints` to produce `wall_solids`.  
4. **Resolve Door Positions**:  
   - Execute `resolve_door_positions` with `split_axes` and `wall_axes` to generate `door_positions`.  
5. **Cut Openings**:  
   - Apply `cut_openings` to `wall_solids` using `door_positions` to finalize `walls_with_openings`.  
6. **Final Validation**:  
   - Use `inspect` to verify `walls_with_openings` is in `available_outputs`.  
   - Ensure all prerequisites (e.g., `wall_solids`, `door_positions`) are present.  
7. **Publish**:  
   - Use `publish` only when `walls_with_openings` is confirmed in inventory.  

## Cautions
- **Missing Wall Footprints**: If `wall_footprints` are not in starting_stock, explicitly call `build_wall_footprints` before `extrude_walls`.  
- **Calibration Dependency**: Ensure `metric_mosaic` is calibrated (via `calibrate_mosaic`) if alignment issues arise.  
- **No Redundant Steps**: Avoid repeating operations (e.g., `build_wall_footprints` cannot be reused after completion).  
- **Resource Limits**: Monitor `work_units` (12 available) to avoid exceeding limits during sequential processing.  

Current observations and environment feedback always override this skill.