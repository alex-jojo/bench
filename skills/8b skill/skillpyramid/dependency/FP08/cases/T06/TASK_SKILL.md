# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using assembled plan data and metric calibration, ensuring sequential dependency on wall processing steps.

## Possible Strategies
1. Verify availability of `assembled_plan` and `metric_mosaic` from starting stock
2. Extrude wall footprints into full-height solids (`extrude_walls`)
3. Cut scheduled openings in wall solids to create `walls_with_openings` (critical prerequisite for door position resolution)
4. Resolve door positions using metric calibration and wall openings
5. Publish final `door_positions` output

## Retrieved Lessons
- **dependency-fp08-r11**: Requires `walls_with_openings` before `resolve_door_positions` - missing this causes immediate failure
- **dependency-fp08-r20**: Sequential processing is critical - wall extrusion must precede door position resolution
- **complete-model-assembly-workflow**: Emphasizes strict dependency chain for spatial consistency

## Execution Checklist
- [ ] Confirm `assembled_plan` and `metric_mosaic` are in inventory
- [ ] Execute `extrude_walls` to generate `wall_solids`
- [ ] Perform `cut_openings` to create `walls_with_openings`
- [ ] Run `resolve_door_positions` using `walls_with_openings` and `metric_mosaic`
- [ ] Use `publish` when `door_positions` is confirmed in inventory

## Cautions
- Failure occurs if `walls_with_openings` is missing - this is a hard dependency
- Order is critical: door resolution must follow wall extrusion and opening cuts
- Verify all intermediate outputs with `inspect` before proceeding to next step
- Do not attempt `resolve_door_positions` without first completing `cut_openings`

Current observations and environment feedback always override this skill.