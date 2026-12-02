# Wall Model with Openings Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a wall model with all scheduled openings cut (`walls_with_openings`) from a pre-assembled plan and calibrated fragments.

## Possible Strategies
1. Verify wall network construction from plan axes (split_axes, wall_axes)
2. Generate full-height wall solids (wall_solids)
3. Locate door positions in model coordinates (door_positions)
4. Cut openings in wall solids to produce walls_with_openings
5. Confirm deliverable completeness before publication

## Retrieved Lessons
- **floor-plan-assembly-publication-workflow**: Confirms that wall_network and door_positions are prerequisites for cut_openings
- **dependency-fp01-r11**: Shows that extrude_walls and resolve_door_positions are required for opening fabrication
- **dependency-fp01-r14**: Validates the sequence: wall axes → split intersections → weld endpoints → extrude walls → resolve door positions → cut openings

## Execution Checklist
1. [Check] Confirm wall_network is in inventory. If missing:
   - Run `weld_endpoints` using split_axes and wall_axes from starting_stock
2. [Check] Confirm wall_solids is in inventory. If missing:
   - Run `extrude_walls` (requires wall_network from step 1)
3. [Check] Confirm door_positions is in inventory. If missing:
   - Run `resolve_door_positions` using assembled_plan from starting_stock
4. [Check] Confirm walls_with_openings is in inventory. If missing:
   - Run `cut_openings` using wall_solids (step 2) and door_positions (step 3)
5. [Check] Use `inspect` to confirm all required outputs are present
6. [Final] Run `publish` only when walls_with_openings is confirmed in available_outputs

## Cautions
- Ensure wall_network is generated before extruding walls (missing wall_network voids candidate)
- Verify door_positions are resolved before cutting openings (incomplete door data causes void)
- Monitor work_units consumption (max 12 available; 4-5 steps likely needed)
- Do not repeat completed processing (redundant actions void the candidate)
- Confirm all required outputs are in starting_stock before processing (assembled_plan, split_axes, wall_axes)

Current observations and environment feedback always override this skill.