# Wall Preparation with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare walls with scheduled openings by sequentially extruding wall footprints, resolving door positions, and cutting openings using available axes and calibration data.

## Possible Strategies
1. Use `build_wall_footprints` to establish foundational wall structures
2. Extrude walls into full-height solids using `extrude_walls`
3. Resolve door positions with `resolve_door_positions` using split axes and metric calibration
4. Cut openings in wall solids with `cut_openings`

## Retrieved Lessons
- **dependency-fp12-r13**: Requires `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` sequence
- **dependency-fp12-r18**: Emphasizes axis splitting before opening cuts
- **dependency-fp12-r09**: Confirms wall extrusion must precede opening operations
- **dependency-fp12-r17**: Highlights publication requirements for wall solids and door positions

## Execution Checklist
1. **Verify Prerequisites**: Confirm `assembled_plan`, `metric_mosaic`, `split_axes`, and `wall_axes` are available (starting stock)
2. **Build Wall Footprints**: 
   - Action: `build_wall_footprints`
   - Input: None (automatically derived from starting stock)
   - Output: `wall_footprints`
   - Check: Confirm `wall_footprints` appears in available_outputs
3. **Extrude Walls**: 
   - Action: `extrude_walls`
   - Input: `wall_footprints` (from previous step)
   - Output: `wall_solids`
   - Check: Confirm `wall_solids` appears in available_outputs
4. **Resolve Door Positions**: 
   - Action: `resolve_door_positions`
   - Input: `split_axes` (from starting stock) + `metric_mosaic` (from starting stock)
   - Output: `door_positions`
   - Check: Confirm `door_positions` appears in available_outputs
5. **Cut Openings**: 
   - Action: `cut_openings`
   - Input: `wall_solids` (from step 3) + `door_positions` (from step 4)
   - Output: `walls_with_openings`
   - Check: Confirm `walls_with_openings` appears in available_outputs
6. **Final Inspection**: 
   - Action: `inspect`
   - Input: None
   - Output: Available_outputs list
   - Check: Confirm `walls_with_openings` is present and no errors
7. **Publish Deliverable**: 
   - Action: `publish`
   - Input: `walls_with_openings` (from step 5)
   - Output: Task completion

## Cautions
- Avoid repeating `extrude_walls` if `wall_solids` already exists
- Verify `split_axes` compatibility with `metric_mosaic` calibration
- Monitor work unit consumption (12 units available)
- If `walls_with_openings` is missing, recheck door position resolution
- Do not skip `resolve_door_positions` even if door data appears implicit

Current observations and environment feedback always override this skill.