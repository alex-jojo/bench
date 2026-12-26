# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using sequential calibration, wall network preparation, and door position calculation to satisfy the target deliverable.

## Possible Strategies
1. Assemble source_sheets into a unified plan using `stitch_sheets`
2. Calibrate the assembled drawing using `calibrate_mosaic`
3. Extract and process wall axes into a continuous network via `extract_wall_axes` → `split_intersections` → `weld_endpoints`
4. Resolve door positions using `resolve_door_positions` with the fully resolved wall network
5. Verify all required outputs are present before publication

## Retrieved Lessons
- **Calibration First**: `calibrate_mosaic` must precede `extract_wall_axes` to establish metric alignment (from dependency-fp02-r01)
- **Network Preparation**: `split_intersections` and `weld_endpoints` are required to create a coherent `wall_network` (from dependency-fp02-r01)
- **Resolution Dependency**: `resolve_door_positions` must execute before `publish` and requires `wall_network` and `assembled_plan` (from dependency-fp02-r07)
- **Sequential Execution**: Wall preparation steps (extrusion and opening cuts) are prerequisites for door position resolution (from wall-openings-preparation)

## Execution Checklist
- [ ] Confirm `source_sheets` is in available_outputs
- [ ] Execute `stitch_sheets` to produce `assembled_plan`
- [ ] Run `calibrate_mosaic` to generate `metric_mosaic`
- [ ] Perform `extract_wall_axes` → `split_intersections` → `weld_endpoints` to create `wall_network`
- [ ] Verify `assembled_plan`, `metric_mosaic`, and `wall_network` are present
- [ ] Execute `resolve_door_positions` to produce `door_positions`
- [ ] Confirm `door_positions` is in available_outputs
- [ ] Use `publish` when all required outputs are confirmed and work units remain sufficient

## Cautions
- Calibration must precede door position resolution
- Wall network preparation is required before resolving door positions
- Ensure all prerequisite outputs are present before executing each step
- Monitor remaining work units to avoid exceeding resource limits
- This workflow assumes starting_stock includes `source_sheets` and requires sequential execution of all steps

Current observations and environment feedback always override this skill.