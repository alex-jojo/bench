# Sequential Wall/Opening Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process walls and scheduled openings in model construction when starting with an assembled plan. The goal is to generate `walls_with_openings` by sequentially extruding walls, tracing rooms, resolving door positions, and cutting openings.

## Possible Strategies
1. **Extrude Walls**: Generate full-height wall solids from the assembled plan.
2. **Trace Rooms**: Identify room boundaries to establish spatial context.
3. **Resolve Door Positions**: Map scheduled openings in model coordinates.
4. **Cut Openings**: Modify walls to incorporate door positions.
5. **Publish**: Confirm all artifacts are in inventory.

## Retrieved Lessons
- **sequential-wall-door-processing**: Workflow sequencing for wall and door operations.
- **dependency-fp04-r05**: Required steps for generating `walls_with_openings` (trace_rooms → resolve_door_positions → cut_openings).
- **dependency-fp04-r04**: Resource management for work units and calls.

## Execution Checklist
1. **Inspect Inventory**: Verify `assembled_plan` is available (starting stock).
2. **Extrude Walls**: Use `extrude_walls` to generate `wall_solids` if not already present.
3. **Trace Rooms**: Run `trace_rooms` to produce `room_boundaries` (prerequisite for door resolution).
4. **Resolve Door Positions**: Execute `resolve_door_positions` to generate `door_positions`.
5. **Cut Openings**: Apply `cut_openings` to `wall_solids` to create `walls_with_openings`.
6. **Publish**: Use `publish` only when `walls_with_openings` is confirmed in `available_outputs`.

## Cautions
- **Resource Constraints**: Ensure sufficient work units (≥1) and calls (≥1) remain after each step.
- **Order Dependency**: `cut_openings` requires `wall_solids` and `door_positions` to be available.
- **Single-Use Processing**: Do not repeat completed steps (e.g., `extrude_walls`).
- **Inventory Checks**: Always inspect `available_outputs` before proceeding to confirm inputs are present.

Current observations and environment feedback always override this skill.