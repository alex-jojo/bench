# Door Position Resolution from Assembled Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using an assembled plan and metric mosaic, ensuring all prerequisite steps are completed.

## Possible Strategies
1. Verify `assembled_plan` and `metric_mosaic` are available from starting stock
2. Extract wall axes from the metrically calibrated plan
3. Split axes at intersections to resolve geometries
4. Weld endpoints into a coherent wall network
5. Resolve door positions using the validated wall network

## Retrieved Lessons
- **Wall Network Dependency**: `resolve_door_positions` requires a validated wall network (dependency-fp02-r01)
- **Sequential Processing**: Must follow axis extraction → splitting → welding (sequential-floor-plan-assembly)
- **Publication Readiness**: Requires all outputs (`door_positions`) before `publish` (dependency-fp02-r20)

## Execution Checklist
- [ ] Confirm `assembled_plan` and `metric_mosaic` are in inventory
- [ ] Execute `extract_wall_axes` (input: `metric_mosaic` → output: `wall_axes`)
- [ ] Run `split_intersections` (input: `wall_axes` → output: `split_axes`)
- [ ] Perform `weld_endpoints` (input: `split_axes` → output: `wall_network`)
- [ ] Apply `resolve_door_positions` (input: `wall_network` → output: `door_positions`)
- [ ] Use `publish` when `door_positions` is confirmed

## Cautions
- Do not skip wall network formation steps
- Avoid repeating completed operations
- Verify all prerequisites before each tool call
- Ensure `door_positions` is the only required output for submission

Current observations and environment feedback always override this skill.