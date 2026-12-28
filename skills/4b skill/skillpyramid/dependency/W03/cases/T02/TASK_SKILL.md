# Tune Unit Direct

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the tuning-station output (`output:tune_unit`) by directly executing the `tune_unit` tool when no prerequisites are required, as confirmed by the starting stock.

## Possible Strategies
Execute the `tune_unit` tool directly since no prerequisites are indicated in the starting stock. No prior processing steps are needed, and the tool's output is the target.

## Retrieved Lessons
- The `tune_unit` tool is the sole valid path to `output:tune_unit` (dependency-w03-r07).
- Direct execution of `tune_unit` is possible when the calibrated fixture (`output:calibrate_bench`) is available in the starting stock (dependency-w03-r07).
- The `finish_work_order` tool is used for submission when the target output is achieved (dependency-w03-r07).

## Execution Checklist
1. **Check starting stock**: Confirm no prior operations are performed (as per initial observation).
2. **Run `tune_unit`**: Execute the tuning-station processing tool to produce `output:tune_unit`.
3. **Submit via `finish_work_order`**: Use the designated submission tool to end the work order after successful processing.

## Cautions
- Ensure no missing prerequisites exist (starting stock confirms none are performed).
- If `tune_unit` fails, no alternative pathways are tested, as the tool is the only valid option.
- Always verify outputs via `inspect` before submission, though it is not required for this task.

Current observations and environment feedback always override this skill.