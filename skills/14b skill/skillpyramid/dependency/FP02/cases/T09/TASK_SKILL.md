# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor-plan model (room floors + walls with door openings) from assembled_plan and source_sheets using minimal processing steps.

## Possible Strategies
1. Extract wall axes from assembled_plan
2. Weld endpoints to form wall network
3. Build wall footprints
4. Extrude walls to create solids
5. Resolve door positions in model coordinates
6. Cut openings in walls
7. Trace room boundaries
8. Build floor slabs
9. Publish final model

## Retrieved Lessons
- **dependency-fp02-r12**: Confirmed that wall_network, split_axes, and assembled_plan are pre-existing prerequisites for wall-opening generation and room tracing
- **generate-walls-with-openings**: Validated that extrude_walls → resolve_door_positions → cut_openings sequence is required for walls_with_openings
- **dependency-fp02-r17**: Established that build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs is a valid sequence when starting with assembled_plan

## Execution Checklist
1. Use `extract_wall_axes` to derive wall_axes from assembled_plan
2. Use `weld_endpoints` to join wall axes into wall_network
3. Use `build_wall_footprints` to create wall_footprints
4. Use `extrude_walls` to generate wall_solids from wall_footprints
5. Use `resolve_door_positions` to locate openings in model coordinates
6. Use `cut_openings` to create walls_with_openings from wall_solids and door_positions
7. Use `trace_rooms` to identify room_boundaries using wall_network
8. Use `build_floor_slabs` to create floor_slabs from room_boundaries
9. Use `publish` when all required outputs (floor_slabs, walls_with_openings) are confirmed in inventory

## Cautions
- Avoid recalibrating fragments unless metric_mosaic is explicitly required
- Ensure door_positions are resolved before wall extrusion
- Verify wall_network/wall_axes are not required unless room boundaries need explicit definition
- Do not repeat operations like build_floor_slabs or cut_openings as they will void the candidate
- Confirm all required artifacts (walls_with_openings, floor_slabs) are present before invoking publish

Current observations and environment feedback always override this skill.