# Tune-Station Output Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `tune_unit` output by executing the tuning station tool when all required inputs (treated core, activated joint, formed core) are available in the starting stock.

## Possible Strategies
- Directly execute the `tune_unit` tool since all required inputs are pre-supplied.
- Confirm the output is generated and submit via `finish_work_order` after successful processing.

## Retrieved Lessons
- Use direct tool execution when inputs are available.
- Prioritize submission after successful processing.
- Follow the sequence of operations outlined in the product assembly workflow to ensure all dependencies are met.

## Execution Checklist
1. **Verify Inputs**: Ensure the treated core, activated joint, and formed core are available in the starting stock.
2. **Run Tuning Station**: Execute the `tune_unit` tool to produce the required output.
3. **Inspect Results**: Use the `inspect` tool to confirm the output is generated and all operations are recorded.
4. **Submit Product**: Call `finish_work_order` to submit the completed product for acceptance.

## Cautions
- Ensure no missing prerequisites exist before executing the tool.
- Avoid redundant operations that could waste work units.
- If the `tune_unit` fails, recheck the starting stock for any unmet dependencies (e.g., missing shape_joint or calibration steps).
- Always confirm the submission tool (`finish_work_order`) is used when the workpiece meets the target criteria.