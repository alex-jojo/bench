# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using existing plan data and metric calibration.

## Possible Strategies
1. Verify availability of required plan fragments (assembled_plan, metric_mosaic)
2. Construct wall network from existing axes data
3. Trace room boundaries to establish spatial context
4. Resolve door positions using metric calibration
5. Confirm output completeness before submission

## Retrieved Lessons
- **Wall Network Preparation**: Must execute `extract_wall_axes`, `split_intersections`, and `weld_endpoints` to form a coherent wall network before tracing rooms (dependency-fp04-r01).
- **Metric Calibration**: Requires `metric_mosaic` from starting_stock for coordinate alignment (dependency-fp04-r01).
- **Room Boundary Dependency**: `resolve_door_positions` requires `room_boundaries` from `trace_rooms` (dependency-fp04-r01).
- **Publication Requirements**: Must confirm all required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) are present before using `publish` (dependency-fp04-r18).

## Execution Checklist
1. **Verify Starting Inventory**:
   - Confirm `assembled_plan` and `metric_mosaic` are available (starting_stock)
   - Check for existing `wall_axes` or `split_axes` in available_outputs

2. **Construct Wall Network**:
   - If `wall_network` not present: 
     - Execute `extract_wall_axes` (produces `wall_axes`)
     - Execute `split_intersections` (produces `split_axes`)
     - Execute `weld_endpoints` (produces `wall_network`)

3. **Trace Room Boundaries**:
   - Execute `trace_rooms` (produces `room_boundaries`)

4. **Resolve Door Positions**:
   - Execute `resolve_door_positions` (produces `door_positions`)

5. **Final Verification**:
   - Use `inspect` to confirm `door_positions` is in available_outputs
   - Ensure all required outputs are present before submission

6. **Submission**:
   - Execute `publish` when all artifacts are confirmed in inventory

## Cautions
- Missing `wall_network` components will prevent successful room tracing
- Requires valid metric calibration references (metric_mosaic)
- Final verification through inspection is recommended before submission
- Avoid repeating completed processing operations
- Ensure all required outputs are present before using `publish`