# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using existing plan data and required calibration steps.

## Possible Strategies
1. Verify required inputs are available in the starting stock
2. Execute trace_rooms to generate room boundaries
3. Resolve door positions using the calibrated plan data
4. Publish the final door positions output

## Retrieved Lessons
- From dependency-fp04-r01: Requires trace_rooms → resolve_door_positions sequence with metric_mosaic calibration
- From dependency-fp04-r18: Missing floor slabs or door openings invalidate publication
- From dependency-fp04-r09: Wall network preparation (split_intersections, weld_endpoints) is prerequisite for room tracing

## Execution Checklist
1. **Verify Inputs**: Confirm 'assembled_plan', 'metric_mosaic', and 'wall_network' are available in starting stock
2. **Trace Rooms**: Execute `trace_rooms` to generate 'room_boundaries' (required for door positioning)
3. **Resolve Positions**: Execute `resolve_door_positions` to locate openings in model coordinates
4. **Publish Output**: Use `publish` to export 'door_positions' when all required outputs are confirmed

## Cautions
- Ensure 'room_boundaries' is generated before attempting door position resolution
- Verify all required outputs are present before submission
- Avoid redundant processing of completed operations
- Check remaining resources before executing resource-intensive steps

Current observations and environment feedback always override this skill.