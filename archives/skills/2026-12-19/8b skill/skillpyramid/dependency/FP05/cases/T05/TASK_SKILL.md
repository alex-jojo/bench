# Wall Openings Processing Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by sequentially extruding walls from footprints, resolving door positions using axis data, and cutting openings in wall solids.

## Possible Strategies
1. Use split_intersections and weld_endpoints to form wall_network from available split_axes and wall_axes
2. Build wall footprints and extrude them to create wall_solids
3. Resolve door positions using wall_solids and metric calibration
4. Cut openings in wall_solids using resolved door positions

## Retrieved Lessons
- **floor-plan-model-assembly**: Sequential processing of walls and openings is critical
- **dependency-fp05-r14**: Split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings is the required sequence
- **dependency-fp05-r19**: Extrude_walls must precede cut_openings; wall_solids are mandatory for door positioning

## Execution Checklist
1. **Split Intersections**: Use `split_intersections` with `split_axes` (available in starting stock)
2. **Weld Endpoints**: Apply `weld_endpoints` to `wall_axes` (available in starting stock) to create wall_network
3. **Build Wall Footprints**: Execute `build_wall_footprints` using wall_network output
4. **Extrude Walls**: Run `extrude_walls` on wall_footprints output to produce wall_solids
5. **Resolve Door Positions**: Use `resolve_door_positions` with wall_solids and east/west metric data
6. **Cut Openings**: Apply `cut_openings` to wall_solids and door_positions outputs

## Cautions
- Requires all prerequisite outputs (split_axes, wall_axes) from starting stock
- Missing any intermediate output (e.g., wall_network) will block subsequent steps
- Cannot repeat processing steps - each tool is single-use
- Ensure wall_solids are available before resolving door positions
- Verify all required outputs are present before using `publish`

Current observations and environment feedback always override this skill.