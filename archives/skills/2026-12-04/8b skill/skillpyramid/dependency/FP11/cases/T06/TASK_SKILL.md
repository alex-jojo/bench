# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by calibrating fragments, processing wall axes, and constructing a coherent wall network.

## Possible Strategies
1. **Assemble Plan**: Use `stitch_sheets` to combine east/west metric fragments into an assembled plan.
2. **Extract Axes**: Generate wall axes from the assembled plan using `extract_wall_axes`.
3. **Split Intersections**: Break axes at crossings with `split_intersections`.
4. **Weld Endpoints**: Join coincident endpoints into a continuous wall network with `weld_endpoints`.
5. **Resolve Positions**: Apply `resolve_door_positions` to determine openings using the wall network and calibrated metrics.

## Retrieved Lessons
- **Calibration Prerequisite**: `resolve_door_positions` requires `assembled_plan`, `east_metric`, and `west_metric` for coordinate alignment (dependency-fp11-r15).
- **Axis Dependency**: `split_intersections` and `weld_endpoints` must precede `resolve_door_positions` to ensure accurate wall network (dependency-fp11-r15).
- **Sequential Processing**: Wall network construction (`extract_wall_axes → split_intersections → weld_endpoints`) is critical for door position resolution (dependency-fp11-r03).

## Execution Checklist
- **Confirm Inputs**: Ensure `assembled_plan`, `east_metric`, and `west_metric` are in inventory (starting stock provides `east_metric`, `west_metric`; use `stitch_sheets` to generate `assembled_plan`).
- **Extract Axes**: Execute `extract_wall_axes` on `assembled_plan` to produce `wall_axes`.
- **Split Axes**: Run `split_intersections` on `wall_axes` to generate `split_axes`.
- **Weld Network**: Use `weld_endpoints` on `split_axes` to create `wall_network`.
- **Resolve Positions**: Call `resolve_door_positions` with `wall_network`, `east_metric`, and `west_metric` to produce `door_positions`.
- **Final Check**: Verify `door_positions` is in inventory before using `publish`.

## Cautions
- Missing `assembled_plan` or calibration metrics will void the candidate.
- Repeating steps or omitting `split_intersections`/`weld_endpoints` prevents accurate door positioning.
- Starting stock lacks `wall_solids` or `cut_openings`, so focus on axis/network processing only.

Current observations and environment feedback always override this skill.