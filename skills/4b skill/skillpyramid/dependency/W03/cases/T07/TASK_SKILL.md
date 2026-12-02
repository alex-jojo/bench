# Produce Activated Joint

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:activate_joint` by executing the joint-activation process when the required inputs (treated core and calibrated fixture) are already present in the starting stock.

## Possible Strategies
1. Directly run the `activate_joint` tool to produce the required output, as its prerequisites are already met.
2. Verify that no additional steps (e.g., calibration, core forming) are needed, as the starting stock provides all required materials.

## Retrieved Lessons
- **product-creation-pattern**: Confirm that the `activate_joint` tool is part of a sequential workflow but can be executed standalone when prerequisites are met.
- **dependency-w03-r03**: Direct execution of `activate_joint` is validated as the correct pathway for this target.
- **dependency-w03-r08**: The presence of `calibrated_fixture` in the starting stock eliminates the need for calibration steps.

## Execution Checklist
1. **Check Prerequisites**: Confirm that `treated_core` and `calibrated_fixture` are available in the starting stock (already satisfied).
2. **Run `activate_joint`**: Execute the joint-activation station to produce `output:activate_joint`.
3. **Verify Output**: Use `inspect` to confirm the output is generated and no prerequisites are missing.
4. **Submit via `finish_work_order`**: Submit the completed product for acceptance when all required outputs are present.

## Cautions
- Ensure no missing prerequisites before executing `activate_joint` (already satisfied in this case).
- Verify that the output meets acceptance criteria before submission.
- Avoid repeating completed operations, as this would scrap the workpiece.