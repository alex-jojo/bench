# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using calibrated metric sheets and wall network integration when east and west metric fragments are available.

## Possible Strategies
1. Stitch east/west metric sheets into an assembled plan
2. Extract and process wall axes to create a coherent wall network
3. Trigger a reusable wall-openings workflow to generate door positions
4. Verify output availability before final submission

## Retrieved Lessons
- **dependency-fp09-r01**: Requires sheet calibration and wall network construction for position resolution
- **dependency-fp09-r12**: Directly resolves door positions via wall network integration
- **dependency-fp09-r07**: Uses wall-openings-workflow to generate door_positions as a byproduct

## Execution Checklist
- **Check Starting Stock**: Confirm `east_metric`, `west_metric`, and `source_sheets` are available
- **Stitch Sheets**: Execute `stitch_sheets` with `east_metric` and `west_metric` to create `assembled_plan`
- **Extract Wall Axes**: Run `extract_wall_axes` on `assembled_plan` to produce `wall_axes`
- **Split Intersections**: Use `split_intersections` on `wall_axes` to generate `split_axes`
- **Weld Endpoints**: Apply `weld_endpoints` to `split_axes` for `wall_network`
- **Trigger Wall Openings Workflow**: [reuse skill: wall-openings-workflow | when: `wall_network` exists | provides: `door_positions`]
- **Verify Output**: Confirm `door_positions` appears in `available_outputs`
- **Submit Result**: Use `publish` when `door_positions` is confirmed and `remaining_calls` > 0

## Cautions
- Requires exact sheet calibration; missing intermediate outputs will block resolution
- Cannot reuse `door_positions` if already produced in the inventory
- Work units must cover stitching, axis processing, and workflow execution
- Ensure `wall_network` is fully formed before triggering the workflow

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: wall-openings-workflow | when: the workflow needs wall-openings-workflow | provides: Generates walls with openings via extrusion, door positioning, and cutting]