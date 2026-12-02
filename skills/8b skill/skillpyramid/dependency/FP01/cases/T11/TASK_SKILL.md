# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for all enclosed rooms using calibrated drawing fragments, wall network analysis, and room boundary tracing.

## Possible Strategies
1. Confirm assembled_plan from starting_stock
2. Calibrate east/west fragments for metric alignment
3. Extract and split wall axes at intersections
4. Create continuous wall network from endpoints
5. Trace enclosed room boundaries
6. Construct floor slabs using room boundaries

## Retrieved Lessons
- **Wall Network Dependency**: Requires `weld_endpoints` to create `wall_network` before `trace_rooms` (from dependency-fp01-r12)
- **Room Boundary Requirement**: `build_floor_slabs` depends on `room_boundaries` from `trace_rooms` (from dependency-fp01-r12)
- **Sequential Processing**: Must follow `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` (from modularized-floor-plan-assembly-schema)
- **Critical Artifact**: `floor_slabs` must be present in inventory before `publish` (from dependency-fp01-r03)

## Execution Checklist
- Confirm `assembled_plan` is in available_outputs
- Execute `weld_endpoints` to create `wall_network` if not present
- Run `trace_rooms` to generate `room_boundaries` using `wall_network`
- Verify `room_boundaries` and `wall_network` are confirmed
- Call `build_floor_slabs` with `room_boundaries` as input
- Confirm `floor_slabs` is in available_outputs
- Use `publish` when all required outputs (floor_slabs, walls_with_openings, room_boundaries) are confirmed

## Cautions
- Missing `wall_network` or `room_boundaries` will void the workflow
- Cannot skip `trace_rooms` if room boundaries are required
- Ensure all prior steps (calibration, wall processing) are completed before floor slab construction
- `publish` fails if `floor_slabs` is missing from inventory

Current observations and environment feedback always override this skill.