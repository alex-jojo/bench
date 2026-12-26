# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using metric-calibrated drawing fragments and wall network data.

## Possible Strategies
1. Assemble east/west fragments into coordinated plan using `stitch_sheets`
2. Extract and split wall axes with `extract_wall_axes` and `split_intersections`
3. Weld endpoints into continuous network with `weld_endpoints`
4. Resolve door positions from wall openings with `resolve_door_positions`

## Retrieved Lessons
- **Wall Network Prerequisite**: `resolve_door_positions` requires `wall_network` (dependency-fp05-r01)
- **Explicit Tool Use**: `resolve_door_positions` is the sole producer of `door_positions` (dependency-fp05-r05)
- **Sequential Processing**: Wall network formation must precede door resolution (dependency-fp05-r16)

## Execution Checklist
1. **Assemble Plan**: Use `stitch_sheets` to combine east/west fragments (starting_stock includes `source_sheets`, `east_metric`, `west_metric`)
2. **Extract Axes**: Run `extract_wall_axes` on assembled plan
3. **Split Intersections**: Apply `split_intersections` to refine axes
4. **Weld Network**: Execute `weld_endpoints` to create continuous wall network
5. **Resolve Positions**: Call `resolve_door_positions` to locate openings in model coordinates
6. **Verify Output**: Use `inspect` to confirm `door_positions` is in inventory
7. **Submit Result**: Use `publish` when all required outputs are available

## Cautions
- Requires complete metric calibration of east/west fragments
- Missing wall network will block door resolution
- Do not repeat processing steps - each is single-use
- Ensure all prerequisites (assembled_plan, split_axes) are available before welding

Current observations and environment feedback always override this skill.