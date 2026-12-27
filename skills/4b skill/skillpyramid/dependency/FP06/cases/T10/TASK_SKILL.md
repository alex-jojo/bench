# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates using the supplied drawing fragments and available tools.

## Possible Strategies
1. Use the `resolve_door_positions` tool to directly generate door positions from the source sheets.
2. Confirm the output is available in the inventory before publication.
3. Leverage pre-existing calibration (e.g., `calibrate_mosaic`) if needed, but avoid redundant steps.

## Retrieved Lessons
- `resolve_door_positions` is the direct method for generating door positions (dependency-fp06-r01).
- Pre-existing source sheets eliminate the need for fragment calibration (dependency-fp06-r16).
- Publication requires confirmation of `door_positions` in the inventory (dependency-fp06-r10).

## Execution Checklist
1. **Execute `resolve_door_positions`**: Apply the tool to the source sheets to generate `door_positions`.
2. **Inspect inventory**: Confirm `door_positions` is in `available_outputs` after processing.
3. **Publish**: Use the `publish` tool only when `door_positions` is confirmed in the inventory.

## Cautions
- Avoid recalibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) as source sheets are already in starting stock.
- Ensure work units are sufficient for single-use processing (`resolve_door_positions` costs 1 work unit).
- Do not skip `resolve_door_positions` if `door_positions` is required for publication.
- Verify that no other steps (e.g., `cut_openings`) are needed if `door_positions` is already sufficient for the deliverable.

Current observations and environment feedback always override this skill.