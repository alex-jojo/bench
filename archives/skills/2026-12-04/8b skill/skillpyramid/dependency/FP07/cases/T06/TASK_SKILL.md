# Door Position Resolution in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by sequentially preparing a wall network, tracing room boundaries, and applying door position resolution using calibrated metrics.

## Possible Strategies
1. Assemble fragmented sheets into a unified plan using `stitch_sheets`
2. Extract and split wall axes to create a coherent wall network
3. Weld endpoints and trace rooms to define structural boundaries
4. Resolve door positions using the prepared wall network and room boundaries

## Retrieved Lessons
- **Wall Network Preparation**: Requires sequential execution of `split_intersections`, `weld_endpoints`, and `trace_rooms` to establish valid door positioning context (dependency-fp07-r03)
- **Metric Calibration**: Must use existing `east_metric` and `west_metric` for plan alignment before resolving positions (dependency-fp07-r07)
- **Prerequisite Dependency**: Cannot execute `resolve_door_positions` without complete wall network and room boundaries (dependency-fp07-r11)

## Execution Checklist
1. **Assemble Plan**: 
   - Use `stitch_sheets` with `source_sheets` to create `assembled_plan`
   - Verify `assembled_plan` appears in available_outputs

2. **Extract Wall Axes**: 
   - Execute `extract_wall_axes` on `assembled_plan`
   - Confirm `wall_axes` is available

3. **Split Intersections**: 
   - Run `split_intersections` on `wall_axes`
   - Ensure `split_axes` is generated

4. **Weld Endpoints**: 
   - Apply `weld_endpoints` to `split_axes`
   - Verify `wall_network` is produced

5. **Trace Rooms**: 
   - Use `trace_rooms` on `wall_network`
   - Confirm `room_boundaries` appears in inventory

6. **Resolve Positions**: 
   - Execute `resolve_door_positions` with `wall_network` and `room_boundaries`
   - Validate `door_positions` is generated

7. **Publish Output**: 
   - Use `publish` when `door_positions` is confirmed in inventory
   - Ensure all required outputs are present before submission

## Cautions
- Missing any prerequisite output (wall_network, room_boundaries) will block door position resolution
- Cannot reuse `resolve_door_positions` after it has been executed
- Requires `east_metric` and `west_metric` for plan calibration
- Must execute in sequential order; skipping steps voids the network
- Final submission requires all artifacts to be in confirmed inventory

Current observations and environment feedback always override this skill.