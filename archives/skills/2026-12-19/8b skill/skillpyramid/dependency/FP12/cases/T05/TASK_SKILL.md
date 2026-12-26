# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by sequentially extruding walls, resolving door positions using axis data, and cutting openings in wall solids.

## Possible Strategies
1. Extrude wall footprints to create full-height wall solids (`wall_solids`)
2. Resolve door positions using split axes and metric calibration
3. Cut scheduled openings in wall solids using resolved door positions

## Retrieved Lessons
- **Wall Extrusion**: `extrude_walls` requires `wall_footprints` from starting stock (implicit in workflow)
- **Door Positioning**: `resolve_door_positions` uses `split_axes` and `metric_mosaic` for coordinate alignment
- **Opening Cut**: `cut_openings` needs both `wall_solids` and `door_positions` as prerequisites

## Execution Checklist
- [ ] Confirm `wall_solids` is available (from `extrude_walls` using `wall_footprints`)
- [ ] Execute `resolve_door_positions` with `split_axes` and `metric_mosaic` to get `door_positions`
- [ ] Run `cut_openings` on `wall_solids` with `door_positions` to produce `walls_with_openings`
- [ ] Verify `walls_with_openings` appears in `available_outputs` via `inspect`
- [ ] Use `publish` when all required outputs (`walls_with_openings`, `assembled_plan`, `metric_mosaic`) are confirmed

## Cautions
- Requires `wall_solids` as input for `cut_openings`; missing inputs void workflow
- Must execute `resolve_door_positions` before `cut_openings` for accurate openings
- Starting stock includes `split_axes` and `metric_mosaic` for calibration
- Final `publish` requires all artifacts in inventory with remaining calls ≥ 1
Current observations and environment feedback always override this skill.