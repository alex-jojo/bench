# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate the cutting of scheduled openings in walls to produce `walls_with_openings`, ensuring all required inputs are available and processing steps are executed in the correct order.

## Possible Strategies
1. **Check for Pre-existing Wall Solids**: Verify if `wall_solids` is already in the confirmed inventory. If not, extrude walls using `extrude_walls` to generate them.
2. **Run Cut Openings**: Once `wall_solids` is available, apply `cut_openings` to produce `walls_with_openings`.
3. **Publish Result**: Use `publish` to finalize the deliverable once all required artifacts are confirmed.

## Retrieved Lessons
- **Use `cut_openings`**: Directly produces `walls_with_openings` when `wall_solids` and `door_positions` are available.
- **Extrude Walls if Needed**: If `wall_solids` is missing, use `extrude_walls` to generate it, which requires `wall_axes` (extracted via `extract_wall_axes`).
- **Ensure Input Availability**: All prerequisite steps (e.g., `extract_wall_axes`, `extrude_walls`) must complete successfully before `cut_openings`.

## Execution Checklist
1. **Inspect Inventory**: Check if `wall_solids` is in `available_outputs`.
   - If yes, proceed to step 2.
   - If no, run `extract_wall_axes` to get `wall_axes`, then `extrude_walls` to generate `wall_solids`.
2. **Run `cut_openings`**:
   - Ensure `wall_solids` and `door_positions` are confirmed in the inventory.
   - Execute `cut_openings` to produce `walls_with_openings`.
3. **Publish**:
   - Confirm `walls_with_openings` is in `available_outputs`.
   - Execute `publish` to end the work order.

## Cautions
- **Invalid Inputs**: Do not run `cut_openings` without `wall_solids` or `door_positions`.
- **Single-Use Processing**: Once `extrude_walls` or `cut_openings` is executed, it cannot be repeated.
- **Resource Constraints**: Monitor work units and calls to avoid exceeding limits.
- **Starting Stock Limitations**: `wall_solids` may not be available, requiring `extrude_walls` if necessary.

Current observations and environment feedback always override this skill.