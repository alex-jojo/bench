# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates using the available wall network and assembled plan.

## Possible Strategies
1. Confirm the availability of `wall_network` and `assembled_plan` from the starting stock.
2. Execute the `resolve_door_positions` tool to generate `door_positions`.
3. Verify the output is in the confirmed inventory before publishing.

## Retrieved Lessons
- **dependency-fp01-r01**: Requires `wall_network` and `assembled_plan` for accurate door positioning.
- **complete-model-construction**: Validates sequential calibration and spatial resolution workflows.

## Execution Checklist
1. **Inspect inventory**: Confirm `wall_network` and `assembled_plan` are available (already in starting stock).
2. **Call `resolve_door_positions`**: This tool directly produces `door_positions`, the target output.
3. **Verify output**: Ensure `door_positions` is in the confirmed inventory.
4. **Publish**: Use the `publish` tool only when all required artifacts are confirmed.

## Cautions
- Ensure no prior missing steps (e.g., `wall_solids` must be properly linked to `door_positions`).
- Avoid redundant processing of already completed steps.
- The skill assumes `wall_network` and `assembled_plan` are available from the starting stock.
- If `door_positions` is not generated, recheck input availability or resequence tools.

Current observations and environment feedback always override this skill.