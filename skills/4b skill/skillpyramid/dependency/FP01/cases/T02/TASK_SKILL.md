# Resolve Door Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using existing wall network and axis data from the starting stock.

## Possible Strategies
1. Confirm availability of wall network and axis data from starting stock.
2. Execute `resolve_door_positions` to generate door positions.
3. Validate output compatibility with required attributes.

## Retrieved Lessons
- **dependency-fp01-r16**: Coordinate wall modifications for door position resolution.
- **dependency-fp01-r19**: Integrate missing wall modifications through reusable lower-level skills.
- **dependency-fp01-r10**: Follow sequence validation for floor-plan model construction.

## Execution Checklist
1. **Inspect** current inventory to confirm wall_network and split_axes are available.
2. **Call `resolve_door_positions`** to generate door_positions.
3. **Inspect** again to confirm door_positions is in the confirmed inventory.
4. **Publish** when all required artifacts (door_positions) are validated.

## Cautions
- Ensure `resolve_door_positions` has not been executed previously to avoid redundant processing.
- Verify axis alignment compatibility between wall_network and split_axes.
- Do not skip calibration steps (east_metric, west_metric) without proper validation.
- Current observations and environment feedback always override this skill.