# Resolve Door Positions in Floor Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using existing wall axes, split axes, and assembled plan data to generate `door_positions` for floor plan validation.

## Possible Strategies
1. Leverage `split_axes` and `wall_axes` from starting stock to identify axis intersections
2. Apply `resolve_door_positions` tool to map scheduled openings to model coordinates
3. Validate output against required specifications before final calibration

## Retrieved Lessons
- **dependency-fp06-r11**: Scheduled openings require explicit alignment with wall axes and split intersections
- **floor-plan-model-construction-sequence**: Door position resolution occurs after wall network establishment
- **dependency-fp06-r20**: Calibration steps must precede door position resolution to ensure spatial consistency

## Execution Checklist
1. Confirm `split_axes` and `wall_axes` are available in inventory
2. Execute `resolve_door_positions` to generate `door_positions`
3. Verify `door_positions` matches scheduled openings in model coordinates
4. Ensure `door_positions` is included in confirmed outputs before publishing

## Cautions
- Missing calibration steps between `assembled_plan` and door position resolution will void the candidate
- Reusing completed operations (e.g., `weld_endpoints` after `wall_network` is formed) is prohibited
- `publish` can only be used when all required artifacts (including `door_positions`) are confirmed
- Missing `door_positions` will result in submission rejection, as demonstrated in dependency-fp06-r13

Current observations and environment feedback always override this skill.