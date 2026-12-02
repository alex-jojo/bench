# Formed Core Direct Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the formed core output directly when no prior processing steps are required, leveraging the starting stock's unprocessed state.

## Possible Strategies
1. Execute the `form_core` tool directly since no prior processing is indicated in the starting stock
2. Verify output availability through inspection
3. Submit the completed work order using the designated submission tool

## Retrieved Lessons
- **dependency-w11-r01**: When the target output is directly producible (like `form_core`) and no prerequisites are missing, execute the corresponding tool immediately. This avoids unnecessary steps and aligns with the "single-use processing" constraint.
- **dependency-w11-r20**: Always verify if the target output is already present in `available_outputs` before applying processing tools. In this case, the starting stock explicitly states no prior processing, so `form_core` can be applied without conflict.

## Execution Checklist
1. Confirm starting_stock shows no prior processing operations
2. Execute `form_core` tool to produce `output:form_core`
3. Use `inspect` to verify `output:form_core` is available in `available_outputs`
4. Submit work order using `finish_work_order` when target output is confirmed

## Cautions
- Ensure no missing prerequisites from starting_stock (explicitly stated as "no listed processing operation has been performed")
- Avoid reprocessing if `output:form_core` becomes available later (processing is single-use)
- Verify output availability before submission to prevent invalid submissions

Current observations and environment feedback always override this skill.