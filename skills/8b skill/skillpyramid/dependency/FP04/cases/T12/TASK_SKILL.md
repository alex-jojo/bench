# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model with calibrated walls, floors, and door openings by sequencing missing processing steps and validating outputs before publication.

## Possible Strategies
1. Confirm inventory contains foundational outputs: `assembled_plan`, `door_positions`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_network`
2. Generate missing components: `floor_slabs` (via `build_floor_slabs`), `wall_solids` (via `extrude_walls`), `walls_with_openings` (via `cut_openings`)
3. Validate all required outputs are present before using the `publish` tool

## Retrieved Lessons
- **Critical Outputs**: `floor_slabs` and `walls_with_openings` are mandatory for publication (dependency-fp04-r18)
- **Dependency Order**: `extrude_walls` must precede `cut_openings` (dependency-fp04-r12)
- **Room Tracing**: `trace_rooms` produces `room_boundaries` required for door positioning (dependency-fp04-r01)

## Execution Checklist
1. **Inspect Inventory**: Use `inspect` to confirm `assembled_plan`, `door_positions`, `metric_mosaic`, `room_boundaries`, `split_axes`, and `wall_network` are present
2. **Generate Floor Slabs**: If `floor_slabs` missing, execute `build_floor_slabs` (requires 1 work unit)
3. **Create Wall Solids**: If `wall_solids` missing, execute `extrude_walls` (requires 1 work unit)
4. **Cut Door Openings**: Execute `cut_openings` (requires `wall_solids` and `door_positions` from starting stock)
5. **Validate Completion**: Confirm `floor_slabs`, `walls_with_openings`, and all starting stock outputs are in inventory
6. **Publish Model**: Use `publish` only when all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) are confirmed

## Cautions
- Missing `floor_slabs` or `walls_with_openings` will block publication (dependency-fp04-r18)
- `extrude_walls` must complete before `cut_openings` (dependency-fp04-r12)
- Starting stock assumes `wall_footprints` and `wall_network` are already available
- Do not reuse single-use tools like `build_wall_footprints` after `extrude_walls`

Current observations and environment feedback always override this skill.