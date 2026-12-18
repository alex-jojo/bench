# Create Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding wall footprints, resolving door positions, and cutting openings in wall solids.

## Possible Strategies
1. Confirm wall_footprints are available from starting_stock
2. Extrude wall footprints to create full-height wall solids
3. Resolve door positions from assembled_plan
4. Cut openings in wall solids using resolved door positions

## Retrieved Lessons
- **Extrusion prerequisite**: `extrude_walls` must execute before `cut_openings` (dependency-fp06-r04)
- **Position resolution**: `resolve_door_positions` requires assembled_plan (dependency-fp06-r05)
- **Sequential dependency**: Wall solids must exist before openings can be cut (complete-model-sequence)

## Execution Checklist
- [ ] Confirm `assembled_plan` is in available_outputs
- [ ] Execute `extrude_walls` if `wall_solids` is missing
- [ ] Run `resolve_door_positions` to generate `door_positions`
- [ ] Perform `cut_openings` with `wall_solids` and `door_positions`
- [ ] Verify `walls_with_openings` is in available_outputs
- [ ] Use `publish` when all requirements are met

## Cautions
- Requires `assembled_plan` from starting_stock
- Ensure `wall_solids` exist before attempting to cut openings
- Do not skip `resolve_door_positions` as it provides critical opening coordinates
- Monitor work_units: this workflow consumes 3 work units (extrude_walls, resolve_door_positions, cut_openings)

Current observations and environment feedback always override this skill.