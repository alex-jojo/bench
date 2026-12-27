# Walls with Openings Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare walls with scheduled openings by generating full-height wall solids and cutting the openings to produce the required output.

## Possible Strategies
1. **Generate Wall Solids**: Use `extrude_walls` to create full-height wall solids from wall axes.
2. **Cut Openings**: Apply `cut_openings` to the generated wall solids to produce the required output `walls_with_openings`.
3. **Verify Output**: Confirm the output is present in the confirmed inventory before proceeding.

## Retrieved Lessons
- **Extrude Walls**: The `extrude_walls` tool generates `wall_solids`, which are required for the `cut_openings` step.
- **Cut Openings**: The `cut_openings` tool directly produces `walls_with_openings`, the required output for this task.
- **Sequential Processing**: The `model-construction-pipeline` emphasizes the necessity of sequential calibration and assembly steps.

## Execution Checklist
1. **Check Available Outputs**: Ensure `wall_axes` and `split_axes` are available (from starting stock).
2. **Execute Extrude Walls**: Run `extrude_walls` to generate `wall_solids` (required input for `cut_openings`).
3. **Execute Cut Openings**: Apply `cut_openings` to the generated `wall_solids` to produce `walls_with_openings`.
4. **Confirm Output**: Verify `walls_with_openings` is present in the confirmed inventory.
5. **Publish**: Use `publish` only when all required artifacts (including `walls_with_openings`) are confirmed.

## Cautions
- **Resource Management**: Monitor `work_units` to avoid exceeding limits during `extrude_walls` and `cut_openings`.
- **Dependency Check**: Ensure `wall_solids` are available before attempting `cut_openings`.
- **Single-Use Processing**: Do not repeat completed steps (e.g., `extrude_walls`).
- **Inventory Verification**: Always confirm outputs are in the confirmed inventory before proceeding.

Current observations and environment feedback always override this skill.