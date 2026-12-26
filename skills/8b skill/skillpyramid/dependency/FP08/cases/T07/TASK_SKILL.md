# Create Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by sequentially extruding walls, resolving door positions, and cutting openings.

## Possible Strategies
1. **Verify Wall Footprints**: Confirm `wall_footprints` exist from starting stock or build them if missing.
2. **Extrude Walls**: Generate full-height wall solids (`wall_solids`) from footprints.
3. **Resolve Door Positions**: Locate openings using plan data to produce `door_positions`.
4. **Cut Openings**: Apply resolved door positions to `wall_solids` to create `walls_with_openings`.
5. **Publish**: Submit the final deliverable once all prerequisites are met.

## Retrieved Lessons
- **Cut Openings After Extruding Walls** (`dependency-fp08-r17`): `cut_openings` requires `wall_solids` from `extrude_walls`.
- **Sequential Processing for Walls with Openings** (`dependency-fp08-r14`): `resolve_door_positions` must precede `cut_openings` to define opening locations.
- **Resolving Door Positions Requires Cut Openings** (`dependency-fp08-r11`): `resolve_door_positions` depends on `walls_with_openings` (indirectly validated via failure cases).

## Execution Checklist
1. **Check Wall Footprints**:  
   - Use `inspect` to confirm `wall_footprints` are in inventory.  
   - If missing, execute `build_wall_footprints` (required for `extrude_walls`).  

2. **Extrude Walls**:  
   - Execute `extrude_walls` to produce `wall_solids`.  
   - Verify `wall_solids` is in inventory before proceeding.  

3. **Resolve Door Positions**:  
   - Execute `resolve_door_positions` to generate `door_positions`.  
   - Confirm `door_positions` is available for subsequent steps.  

4. **Cut Openings**:  
   - Execute `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`.  
   - Validate `walls_with_openings` is in inventory.  

5. **Publish**:  
   - Use `publish` to export the deliverable only if `walls_with_openings` is confirmed and resources allow.  

## Cautions
- **Missing Wall Footprints**: If `wall_footprints` are absent, `extrude_walls` will fail. Build them first.  
- **Order Dependency**: Reversing `resolve_door_positions` and `cut_openings` will void the candidate.  
- **Calibration Requirement**: Ensure `assembled_plan` is calibrated (via `calibrate_mosaic` or `stitch_sheets`) if metric alignment is critical.  
- **Resource Limits**: Monitor `work_units` and `remaining_calls` to avoid exceeding limits during operations.  

Current observations and environment feedback always override this skill.