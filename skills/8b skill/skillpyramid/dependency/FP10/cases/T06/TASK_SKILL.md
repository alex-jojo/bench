# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates from an assembled plan and metric mosaic, ensuring compliance with required output specifications.

## Possible Strategies
1. Extract wall axes from the assembled plan
2. Split axes at intersections to form a structured network
3. Weld endpoints to create a cohesive wall network
4. Resolve door positions using the metrically calibrated wall network
5. Verify output availability before final submission

## Retrieved Lessons
- **dependency-fp10-r07**: `resolve_door_positions` must precede `publish` to ensure valid output
- **dependency-fp10-r01**: Requires wall network formation through `split_intersections` and `weld_endpoints`
- **dependency-fp10-r18**: Wall processing sequence validates door position dependency chain

## Execution Checklist
1. **Verify Inputs**: Confirm `assembled_plan` and `metric_mosaic` are available in inventory
2. **Extract Wall Axes**: Execute `extract_wall_axes` using `assembled_plan` to produce `wall_axes`
3. **Split Axes**: Run `split_intersections` on `wall_axes` to generate `split_axes`
4. **Form Network**: Apply `weld_endpoints` to `split_axes` for `wall_network`
5. **Resolve Positions**: Call `resolve_door_positions` with `wall_network` to create `door_positions`
6. **Inspect Output**: Use `inspect` to confirm `door_positions` is in inventory
7. **Submit Work**: Execute `publish` when all required outputs are confirmed

## Cautions
- Ensure all intermediate outputs are available before proceeding
- Avoid redundant processing of completed operations
- Verify metric alignment through `metric_mosaic` before final submission
- Monitor remaining calls and work units to avoid exceeding limits
- Do not omit wall network formation steps required by `resolve_door_positions`

Current observations and environment feedback always override this skill.