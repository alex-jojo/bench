# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with all scheduled openings cut by sequentially resolving door positions and applying them to wall solids.

## Possible Strategies
1. Verify wall_solids existence via inspect
2. Resolve door positions using resolve_door_positions
3. Execute cut_openings with wall_solids and door_positions

## Retrieved Lessons
- **Dependency Order**: `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings` (from dependency-fp04-r19)
- **Critical Prerequisites**: `cut_openings` requires both `wall_solids` and `door_positions` (from dependency-fp04-r02)
- **Work Unit Management**: Ensure 12 work units are sufficient for all operations (from dependency-fp04-r18)

## Execution Checklist
1. **Inspect Inventory**: Use `inspect` to confirm `wall_solids` exists in available_outputs
2. **Resolve Door Positions**: Execute `resolve_door_positions` to generate `door_positions` (requires `room_boundaries` from `trace_rooms`)
3. **Cut Openings**: Run `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`
4. **Submit Deliverable**: Use `publish` when `walls_with_openings` is confirmed in inventory

## Cautions
- Missing `wall_solids` or `door_positions` will prevent successful `cut_openings`
- Ensure `trace_rooms` is completed before `resolve_door_positions`
- Do not repeat `cut_openings` after `walls_with_openings` is already produced
- Monitor remaining work units (12 available)

Current observations and environment feedback always override this skill.