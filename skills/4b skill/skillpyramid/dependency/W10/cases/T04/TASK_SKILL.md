# Tune Unit Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the tuning-station output (`output:tune_unit`) by executing the `tune_unit` tool when all required inputs are available in the starting stock.

## Possible Strategies
Directly execute the `tune_unit` tool since all required inputs (treated core, activated joint, formed core) are already present in the starting stock. No additional processing steps are needed as the acceptance criteria are met.

## Retrieved Lessons
- **product-assembly-workflow-pattern**: Confirms that `tune_unit` is part of a sequential workflow, but in this case, inputs are pre-supplied.
- **dependency-w10-r08**: Validates that `tune_unit` can be executed directly when inputs are available.
- **dependency-w10-r09**: Highlights that all required outputs (including `tune_unit`) must be present for submission.

## Execution Checklist
1. **Verify Inputs**: Confirm that `treated_core`, `activated_joint`, and `formed_core` are available in the starting stock.
2. **Execute Tool**: Run the `tune_unit` tool to generate the `output:tune_unit`.
3. **Submit Result**: Use `finish_work_order` to submit the completed product, as the workpiece meets the target.

## Cautions
- Ensure no prerequisite processing is missing; inputs are already available in starting stock.
- Do not attempt to repeat completed operations, as this will scrap the workpiece.
- Use `inspect` to verify outputs if uncertainty exists, but inputs are confirmed pre-supplied.