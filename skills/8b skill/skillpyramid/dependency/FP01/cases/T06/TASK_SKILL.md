# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by assembling fragmented drawings, constructing a wall network, and applying metric calibration.

## Possible Strategies
1. Stitch east/west fragments into an assembled plan using `stitch_sheets`
2. Extract and process wall axes with `extract_wall_axes` → `split_intersections` → `weld_endpoints` to create `wall_network`
3. Resolve door positions using `resolve_door_positions` with `wall_network` as input
4. Verify all prerequisites are met before final publication

## Retrieved Lessons
- **Wall Network Dependency**: `resolve_door_positions` requires `wall_network` (dependency-fp01-r01)
- **Sequential Processing**: Wall axes must be extracted, split, and welded before door resolution (hierarchical-model-completion-workflow)
- **Coordinate Alignment**: Metric calibration of fragments is critical for accurate positioning (dependency-fp01-r14)

## Execution Checklist
- [ ] Confirm `assembled_plan` exists via `stitch_sheets` (east_metric + west_metric)
- [ ] Extract wall axes with `extract_wall_axes` → produce `wall_axes`
- [ ] Split axes at intersections with `split_intersections` → produce `split_axes`
- [ ] Weld endpoints into network with `weld_endpoints` → produce `wall_network`
- [ ] Resolve door positions with `resolve_door_positions` (requires `wall_network`)
- [ ] Verify `door_positions` is available in inventory
- [ ] Use `publish` to deliver output when all prerequisites are met

## Cautions
- Missing any preprocessing step (e.g., no `wall_network`) will prevent `resolve_door_positions` from succeeding
- Ensure all calibration steps are completed before wall processing
- Do not reuse completed operations - each processing step is single-use
- Check inventory with `inspect` at each decision point

Current observations and environment feedback always override this skill.