# Resolve Door Positions Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using wall axes and room boundaries, leveraging starting stock outputs like east_metric, source_sheets, and west_metric.

## Possible Strategies
1. **Extract Wall Axes**: Use `extract_wall_axes` to generate wall axes from the plan data.
2. **Trace Rooms**: Use `trace_rooms` to identify room boundaries from the wall network.
3. **Resolve Door Positions**: Apply `resolve_door_positions` to map scheduled openings to model coordinates.

## Retrieved Lessons
- **resolve-door-positions**: Requires wall_axes, room_boundaries, and ensures door_positions is produced.
- **extract_wall_axes**: Extracts wall axes across the plan, essential for resolving door positions.
- **trace_rooms**: Identifies room boundaries, critical for spatial context in door positioning.

## Execution Checklist
1. **Check Inventory**: Confirm `wall_axes` and `room_boundaries` are available. If not:
   - Run `extract_wall_axes` to generate `wall_axes`.
   - Run `trace_rooms` to generate `room_boundaries`.
2. **Run Resolve Door Positions**: Execute `resolve_door_positions` using the available `wall_axes` and `room_boundaries`.
3. **Verify Output**: Ensure `door_positions` is in the confirmed inventory.
4. **Publish**: Call `publish` only when `door_positions` is confirmed and all prerequisites are met.

## Cautions
- **Sequential Dependency**: `extract_wall_axes` and `trace_rooms` must complete before `resolve_door_positions`.
- **Single-Use Processing**: Repeating steps voids the candidate; ensure each tool is used once.
- **Starting Stock**: Leverage `east_metric`, `source_sheets`, and `west_metric` to avoid redundant calibrations.
- **Inventory Check**: Always verify `door_positions` is confirmed before publishing to meet submission criteria.