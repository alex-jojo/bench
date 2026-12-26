# Resolve Door Positions Dependency

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Validate `wall_solids` and `assembled_plan` availability before generating `door_positions` to fulfill the work order's requirement.

## Possible Strategies
1. Confirm `wall_solids` and `assembled_plan` are in inventory
2. Generate `wall_solids` from `wall_footprints` if missing
3. Execute `resolve_door_positions` to produce `door_positions`
4. Submit final output via `publish`

## Retrieved Lessons
- **validate-door-prerequisites**: Confirms `wall_solids` and `assembled_plan` availability
- **dependency-fp06-r06**: Requires both `wall_solids` and `assembled_plan` for `resolve_door_positions`
- **resolve-door-positions-before-publication**: Ensures `door_positions` is available before submission

## Execution Checklist
1. **Inspect inventory**: Use `inspect` to confirm `wall_solids` and `assembled_plan` are present
2. **Generate wall solids**: If `wall_solids` is missing, execute:
   - `build_wall_footprints` to create `wall_footprints`
   - `extrude_walls` to generate `wall_solids`
3. **Validate prerequisites**: Execute `validate-door-prerequisites` to confirm both `wall_solids` and `assembled_plan` are available
4. **Resolve door positions**: Execute `resolve_door_positions` to produce `door_positions`
5. **Submit output**: Use `publish` when `door_positions` is confirmed in inventory

## Cautions
- Fails if `wall_solids` or `assembled_plan` is missing
- Cannot execute without explicit validation of prerequisites
- Processing order affects output validity; ensure `wall_solids` is generated before `resolve_door_positions`
- Requires `wall_footprints` for `wall_solids` generation if missing

Current observations and environment feedback always override this skill.