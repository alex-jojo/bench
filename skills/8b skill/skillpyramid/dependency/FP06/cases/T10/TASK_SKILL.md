# Resolve Door Positions Before Publication

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` by validating prerequisite outputs and ensuring they are available in the inventory before final publication.

## Possible Strategies
1. Validate availability of `wall_solids` and `assembled_plan` using `validate-door-prerequisites`
2. Execute `resolve_door_positions` to generate `door_positions`
3. Confirm `door_positions` is in inventory before calling `publish`

## Retrieved Lessons
- **validate-door-prerequisites**: Confirms `wall_solids` (from `extrude_walls`) and `assembled_plan` (from `stitch_sheets`) are available
- **resolve-door-positions-dependency**: Requires validated `wall_solids` and `assembled_plan` before generating `door_positions`
- **dependency-fp06-r03**: Emphasizes prerequisite validation before publication

## Execution Checklist
- [ ] Confirm `wall_solids` and `assembled_plan` are in inventory (use `inspect`)
- [ ] Execute `validate-door-prerequisites` to verify prerequisites
- [ ] Run `resolve_door_positions` to generate `door_positions`
- [ ] Verify `door_positions` is in inventory
- [ ] Use `publish` to export deliverable

## Cautions
- Requires `wall_solids` and `assembled_plan` to be available
- Fails if prerequisites are unmet
- Must be used before `publish` to avoid rejection
- Depends on prior calibration steps for `wall_solids` and `assembled_plan`

Current observations and environment feedback always override this skill.