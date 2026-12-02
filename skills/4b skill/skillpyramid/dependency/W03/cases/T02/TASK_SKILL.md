# Tune-Station Output Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:tune_unit` directly via the tuning station when no prior processing operations are required.

## Possible Strategies
1. Execute the `tune_unit` tool to produce the required output.
2. Verify output availability via `inspect`.
3. Submit the result using `finish_work_order` when the target is met.

## Retrieved Lessons
- **dependency-w03-r07**: The `tune_unit` tool directly produces `output:tune_unit` without requiring prior calibration or core processing.
- **product-creation-pattern**: While this suggests sequential workflows, the current task allows direct execution since no prerequisites are listed in the starting stock.

## Execution Checklist
1. **Check starting stock**: Confirm no prior processing operations are listed (as per task context).
2. **Run `tune_unit`**: Execute the tuning station to generate `output:tune_unit`.
3. **Inspect**: Verify the output is available and no prerequisites are missing.
4. **Submit**: Use `finish_work_order` to end the work order when the target is achieved.

## Cautions
- **No prerequisites**: If any required inputs are absent (e.g., untreated core or unshaped joint), the workpiece is permanently scrapped.
- **Single-use processing**: Repeating completed operations or missing prerequisites invalidates the workpiece.
- **Resource constraints**: Ensure sufficient work units (24 available) are reserved for this step.