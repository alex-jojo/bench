# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms by leveraging room boundaries, wall geometry, and resolved door positions from the assembled plan.

## Possible Strategies
1. Trace room boundaries from the assembled plan using `trace_rooms`
2. Resolve door positions using wall geometry via `resolve_door_positions`
3. Construct floor slabs with `build_floor_slabs` using room boundaries and door positions

## Retrieved Lessons
- **dependency-fp12-r03**: Requires `assembled_plan` and `metric_mosaic` for spatial alignment
- **dependency-fp12-r15**: Mandates wall network formation (`weld_endpoints`) for accurate door positioning
- **dependency-fp12-r08**: Ensures enclosed room detection through validated `room_boundaries`

## Execution Checklist
- Confirm `assembled_plan` is in available_outputs (starting stock)
- Execute `trace_rooms` to produce `room_boundaries` (required for slab placement)
- Verify `wall_network` exists (from `weld_endpoints`) or `wall_solids` (from `extrude_walls`)
- Run `resolve_door_positions` using available wall geometry to generate `door_positions`
- Confirm `door_positions` appears in available_outputs
- Execute `build_floor_slabs` with `room_boundaries` and validated wall geometry
- Verify `floor_slabs` appears in available_outputs
- Use `publish` tool only when `floor_slabs` is confirmed in inventory

## Cautions
- Missing `room_boundaries` or `door_positions` will prevent slab construction
- Requires valid wall geometry (network or solids) for door positioning
- Cannot operate without proper spatial alignment from `assembled_plan`
- Ensure `build_floor_slabs` is executed after all room definitions are finalized

Current observations and environment feedback always override this skill.