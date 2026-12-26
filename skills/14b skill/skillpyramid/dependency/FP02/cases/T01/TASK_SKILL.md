# Generate Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor-plan model (room floors + walls with door openings) from source sheets while minimizing processing calls and ensuring all required outputs are confirmed before publication.

## Possible Strategies
1. Prioritize floor slab generation using wall network and room boundary dependencies
2. Reuse encapsulated wall-opening fabrication workflow for walls_with_openings
3. Verify all required outputs are in inventory before final publication

## Retrieved Lessons
- **generate-walls-with-openings**: Provides pattern for combining wall_solids and door_positions to produce walls_with_openings
- **dependency-fp02-r12**: Demonstrates model assembly workflow requiring build_floor_slabs and walls_with_openings
- **dependency-fp02-r05**: Shows resource management for room floors and walls with strict processing order dependencies

## Execution Checklist
1. Confirm `assembled_plan` is available from starting_stock
2. Execute `weld_endpoints` to generate `wall_network` from `wall_axes`
3. Run `trace_rooms` to produce `room_boundaries` based on `wall_network`
4. Execute `build_floor_slabs` using `room_boundaries` to create floor_slabs
5. Ensure `wall_network` is confirmed before proceeding to wall operations
6. [reuse skill: generate-walls-with-openings] when wall_solids and door_positions are available to produce walls_with_openings
   - This encapsulates: extrude_walls → resolve_door_positions → cut_openings
7. Verify both `floor_slabs` and `walls_with_openings` are in inventory
8. Use `publish` only when all required outputs are confirmed

## Cautions
- Must maintain processing order dependencies (e.g., weld_endpoints before trace_rooms)
- Avoid repeating completed operations (single-use processing)
- Ensure sufficient work_units remain for all required steps (12 available)
- Do not skip verification steps - confirm all outputs are in inventory before publishing
- If `assembled_plan` is missing, consider stitch_sheets or calibration steps first

Current observations and environment feedback always override this skill.