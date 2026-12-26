# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using the assembled plan and available tools.

## Possible Strategies
1. Confirm the availability of `assembled_plan` from the starting stock.
2. Apply the `resolve_door_positions` tool to locate openings in model coordinates.
3. Verify the output `door_positions` is generated and confirmed in the inventory.

## Retrieved Lessons
- **resolve_door_positions**: Directly produces `door_positions` when applied to the assembled plan.
- **stitch_sheets**: Ensures `assembled_plan` is available as a prerequisite for door positioning.
- **calibrate_mosaic**: Provides metric context for accurate coordinate alignment.

## Execution Checklist
1. **Confirm Inventory**: Ensure `assembled_plan` is in the confirmed inventory (from starting stock).
2. **Execute Tool**: Run `resolve_door_positions` to generate `door_positions`.
3. **Verify Output**: Check that `door_positions` is present in `available_outputs`.
4. **Submit**: Use `publish` only when `door_positions` is confirmed and all required artifacts are in the inventory.

## Cautions
- **Dependency Check**: Requires `assembled_plan` as input; missing inputs void the candidate.
- **Single-Use Rule**: `resolve_door_positions` can only be applied once, and its output cannot be reused.
- **Submission Condition**: `publish` is only valid when `door_positions` is confirmed in the inventory. Missing outputs invalidate the submission.
- **Environment Feedback**: Current observations may override this skill if unexpected inputs or outputs are present.

Current observations and environment feedback always override this skill.