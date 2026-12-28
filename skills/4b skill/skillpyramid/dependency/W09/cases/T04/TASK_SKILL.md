# Tune Unit Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the tuning-station output (`output:tune_unit`) when all required inputs (treated core, activated joint, formed core) are pre-supplied in the starting stock.

## Possible Strategies
1. Directly execute the `tune_unit` tool since all required inputs are pre-supplied.
2. Verify input availability before initiating processing.
3. Submit the completed output via `finish_work_order` once production is confirmed.

## Retrieved Lessons
- **product-processing-workflow**: Confirms that `tune_unit` is a valid step in sequential processing after core formation and joint activation.
- **sequential-core-processing-workflow**: Validates that pre-supplied inputs (treated core, activated joint, formed core) meet the prerequisites for `tune_unit`.

## Execution Checklist
1. **Check Input Availability**: Confirm that `treated_core`, `activate_joint`, and `form_core` are present in starting_stock (already satisfied).
2. **Execute Processing**: Run `tune_unit` to generate `output:tune_unit`.
3. **Submit Output**: Use `finish_work_order` to submit the completed product for acceptance.

## Cautions
- Ensure no missing prerequisites: If any input is absent, the process will fail and scrap the workpiece.
- Work units must be available for `tune_unit` (24 units are sufficient).
- Only execute `tune_unit` if all pre-supplied inputs are present; otherwise, the process is invalid.
- Submit via `finish_work_order` only after successful processing of `tune_unit`.

Current observations and environment feedback always override this skill.