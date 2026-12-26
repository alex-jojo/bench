# Wall Model with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with all scheduled openings cut (`walls_with_openings`) using pre-existing plan data and wall network information.

## Possible Strategies
1. Confirm `wall_solids` existence through extrusion if not in starting_stock
2. Resolve door positions in model coordinates
3. Execute `cut_openings` operation to create final wall artifact

## Retrieved Lessons
- From dependency-fp03-r04: `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`)
- From dependency-fp03-r16: Valid sequence is `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`
- From dependency-fp03-r09: `resolve_door_positions` must precede `cut_openings` to ensure coordinate alignment

## Execution Checklist
1. [Check] Confirm `wall_solids` is present in inventory:
   - If missing, execute `extrude_walls` using available `wall_axes` from starting_stock
2. [Action] Execute `resolve_door_positions` to generate `door_positions` (required input for `cut_openings`)
3. [Action] Execute `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`
4. [Verify] Ensure `walls_with_openings` is in confirmed inventory before submission
5. [Action] Use `publish` tool to submit final deliverable

## Cautions
- Do not reprocess existing `wall_network` data from starting_stock
- Ensure `door_positions` are resolved before executing `cut_openings`
- Verify `wall_solids` existence before cutting operations (repeating `extrude_walls` voids the candidate)
- Submission requires both `walls_with_openings` and confirmation of all prerequisite steps

Current observations and environment feedback always override this skill.