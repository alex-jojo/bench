# Deliver Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `door_positions` output by executing `resolve_door_positions` on available floor plan data, ensuring all prerequisites are met before submission.

## Possible Strategies
1. Verify `assembled_plan` and `metric_mosaic` are available from starting_stock
2. Execute `resolve_door_positions` to derive door coordinates
3. Confirm `door_positions` is in inventory before publishing

## Retrieved Lessons
- **dependency-fp10-r07**: `resolve_door_positions` must precede `publish` to generate required output
- **floor-plan-construction-workflow**: Door position resolution is a critical step in the modular construction sequence
- **dependency-fp10-r17**: Openings require explicit cutting after position resolution

## Execution Checklist
- **State Check**: Confirm `assembled_plan` and `metric_mosaic` are in available_outputs
- **Action**: Execute `resolve_door_positions` (no inputs required for this tool)
- **Verification**: Ensure `door_positions` appears in available_outputs
- **Final Action**: Use `publish` when all required outputs (including `door_positions`) are confirmed

## Cautions
- Do not skip `resolve_door_positions` - missing door positions will cause publication rejection
- Verify no other dependencies (like `walls_with_openings`) are required for this specific deliverable
- Avoid executing `resolve_door_positions` if `assembled_plan` calibration is incomplete

Current observations and environment feedback always override this skill.