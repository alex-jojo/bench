# Wall Openings Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by validating prerequisites, resolving door positions, and cutting openings in walls.

## Possible Strategies
1. Validate `wall_network` and `wall_solids` availability using `weld_endpoints` and `extrude_walls` if needed
2. Resolve door positions using `assembled_plan` and `wall_network` with `resolve_door_positions`
3. Cut openings using `wall_solids` and `door_positions` with `cut_openings`

## Retrieved Lessons
- **dependency-fp06-r01**: Requires `assembled_plan` and `wall_network` for door position resolution
- **sequential-wall-prep-with-door-validation**: Validates prerequisites before cutting openings
- **dependency-fp06-r08**: Ensures wall openings workflow depends on validated door positions

## Execution Checklist
- [ ] Confirm `wall_network` exists (execute `weld_endpoints` if missing)
- [ ] Verify `wall_solids` is available (run `build_wall_footprints` → `extrude_walls` if needed)
- [ ] Execute `resolve_door_positions` using `assembled_plan` and `wall_network`
- [ ] Run `cut_openings` with `wall_solids` and `door_positions` outputs
- [ ] Validate `walls_with_openings` is produced
- [ ] Use `publish` to submit final deliverable

## Cautions
- Requires `wall_network` derived from `split_axes` and `wall_axes` inputs
- Cannot proceed without `assembled_plan` or `wall_solids`
- Ensure all prerequisites are validated before executing `cut_openings`
- Monitor work units (12 available) and remaining calls (14)

Current observations and environment feedback always override this skill.