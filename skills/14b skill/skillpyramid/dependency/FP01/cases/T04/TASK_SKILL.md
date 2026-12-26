# Wall Model with Openings Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct wall models with scheduled openings by leveraging pre-prepared plan data and executing wall fabrication operations

## Possible Strategies
1. Use pre-existing plan data (assembled_plan, wall_network) to generate full-height wall solids
2. Resolve door positions in model coordinates
3. Cut openings in wall solids to produce final output

## Retrieved Lessons
- Plan preparation workflow (plan-preparation-workflow) provides essential plan data (assembled_plan, split_axes, wall_network) required for wall modeling
- Wall model construction (dependency-fp01-r17) demonstrates the sequence: extrude walls → resolve door positions → cut openings
- Wall opening fabrication (dependency-fp01-r05) confirms the dependency chain: wall_solids must precede door positioning and opening cuts

## Execution Checklist
1. Confirm presence of `wall_network` in inventory (already in starting_stock)
2. Generate full-height wall solids using `extrude_walls` (produces `wall_solids`)
3. Locate scheduled openings in model coordinates using `resolve_door_positions` (produces `door_positions`)
4. Cut openings in wall solids using `cut_openings` (produces `walls_with_openings`)
5. Verify `walls_with_openings` is in confirmed inventory
6. Use `publish` to submit final deliverable

## Cautions
- Ensure `wall_solids` is generated before resolving door positions
- Verify `door_positions` are resolved before cutting openings
- Do not repeat operations already present in starting_stock (e.g., plan preparation steps)
- Confirm `walls_with_openings` is in inventory before final submission
- Be mindful of remaining_calls (14) and work_units (12) constraints

Current observations and environment feedback always override this skill.