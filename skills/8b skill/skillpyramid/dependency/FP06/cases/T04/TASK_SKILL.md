# Deliver Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by validating wall solids and door positions, then cutting openings in walls.

## Possible Strategies
1. Validate wall solids and assembled plan prerequisites
2. Resolve door positions using assembled_plan and wall_network
3. Cut openings with validated door positions
4. Submit final output

## Retrieved Lessons
- **Validate Wall Prerequisites**: Ensure `wall_solids` (from `extrude_walls`) and `assembled_plan` are available before cutting openings (dependency-fp06-r04)
- **Sequential Wall Preparation**: Build wall footprints → extrude walls → validate door positions → cut openings (sequential-wall-prep-with-door-validation)
- **Dependency Validation**: Confirm `wall_network` and `assembled_plan` are present for door position resolution (dependency-fp06-r01)

## Execution Checklist
1. **Verify Wall Solids**: 
   - Check if `wall_solids` exists in inventory
   - If missing: Execute `build_wall_footprints` (from source_sheets) → `extrude_walls` to generate `wall_solids`

2. **Validate Door Prerequisites**: 
   - Confirm `assembled_plan` (available from starting stock) and `wall_network` (available from starting stock) are present
   - Execute `resolve_door_positions` to generate `door_positions`

3. **Cut Openings**: 
   - Use `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`

4. **Submission**: 
   - Verify `walls_with_openings` is in inventory
   - Execute `publish` to deliver the final output

## Cautions
- Requires `wall_network` and `assembled_plan` in starting stock
- Missing `wall_solids` necessitates `build_wall_footprints` and `extrude_walls` steps
- Ensure all prerequisites are validated before executing `cut_openings` to avoid irreversible failures
- Monitor remaining work units (12 available) and calls (14 remaining) to optimize resource usage

Current observations and environment feedback always override this skill.