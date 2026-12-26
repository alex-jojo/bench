# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using calibrated drawing fragments and wall network data.

## Possible Strategies
1. Stitch east/west fragments into a common frame
2. Extract and split wall axes for structural alignment
3. Weld endpoints into a cohesive wall network
4. Extrude walls to create solid structures
5. Cut openings based on scheduled door positions
6. Resolve final door coordinates from wall openings

## Retrieved Lessons
- **Axis alignment** requires splitting wall axes (split_intersections) and welding endpoints (weld_endpoints) as shown in dependency-fp01-r16
- **Openings data dependency** mandates walls_with_openings before resolving door positions (dependency-fp01-r07)
- **Sequential processing** for walls with openings follows extract_wall_axes → split_intersections → weld_endpoints → extrude_walls → cut_openings → resolve_door_positions (dependency-fp01-r14)

## Execution Checklist
1. **Stitch Sheets**: Use `stitch_sheets` with east_metric and west_metric to create assembled_plan
2. **Extract Axes**: Run `extract_wall_axes` on assembled_plan to get wall_axes
3. **Split Intersections**: Apply `split_intersections` to wall_axes for split_axes
4. **Weld Endpoints**: Execute `weld_endpoints` to form wall_network
5. **Extrude Walls**: Use `extrude_walls` to generate wall_solids
6. **Cut Openings**: Run `cut_openings` to create walls_with_openings
7. **Resolve Positions**: Apply `resolve_door_positions` to obtain door_positions
8. **Publish**: Use `publish` when door_positions is confirmed in inventory

## Cautions
- Missing any intermediate output (e.g., split_axes, wall_network) blocks subsequent steps
- Repeating completed processing voids the candidate
- Ensure all fragments (east_metric, west_metric) are calibrated before stitching
- Verify wall_solids exist before cutting openings
- Only use `publish` when door_positions is confirmed in inventory

Current observations and environment feedback always override this skill.