# Tuning-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:tune_unit` by directly applying the `tune_unit` tool when the `activated_joint` is available in starting stock and no additional prerequisites are required.

## Possible Strategies
1. Verify the `activated_joint` is present in starting stock
2. Execute the `tune_unit` tool to generate the required output
3. Submit the completed workpiece using `finish_work_order`

## Retrieved Lessons
- **dependency-w12-r15**: Confirms `tune_unit` requires all listed outputs but notes the failure suggests unobserved dependencies. However, the task states only `activated_joint` is present in starting stock.
- **direct-tool-application**: Provides pattern for direct tool execution when input is available. Applied here since `activated_joint` is present.

## Execution Checklist
- Confirm `activated_joint` is in starting stock
- Execute `tune_unit` tool
- Verify `output:tune_unit` appears in `available_outputs`
- Submit using `finish_work_order`

## Cautions
- This skill assumes no additional prerequisites beyond `activated_joint`
- If `tune_unit` fails, check for hidden dependencies not detected in starting_stock
- Ensure sufficient work units (minimum 1 required for `tune_unit` execution)
Current observations and environment feedback always override this skill.