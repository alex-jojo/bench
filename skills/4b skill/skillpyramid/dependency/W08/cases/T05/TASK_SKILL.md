# Calibrate Fixture Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform direct calibration of the fixture output when the necessary starting stock (treated core and activated joint) is available, bypassing intermediate steps that are not required for this specific target.

## Possible Strategies
- Directly execute the `calibrate_bench` tool to produce the required output, as the starting stock already contains the necessary inputs (treated core and activated joint).

## Retrieved Lessons
- **product-manufacturing-process-workflow**: Calibrate_bench is a standalone step that can be executed directly if prerequisites are met.
- **dependency-w08-r09**: Input availability (treated core and activated joint) allows skipping non-essential steps.
- **dependency-w08-r06**: While calibration typically follows assembly, this instance allows direct calibration due to pre-supplied inputs.

## Execution Checklist
1. **Verify Input Availability**: Confirm that `output:treat_core` and `output:activate_joint` are present in the starting stock.
2. **Run calibrate_bench**: Execute the `calibrate_bench` tool to produce `output:calibrate_bench`.
3. **Inspect and Submit**: Use `inspect` to confirm the output is available, then submit via `finish_work_order` to end the work order.

## Cautions
- Ensure no prior processing steps (e.g., shape_joint, assemble_unit) are required for this target, as they are not explicitly needed here.
- If `inspect` reveals missing prerequisites, re-evaluate the workflow to include necessary steps.
- Always verify that the final submission tool (`finish_work_order`) is applicable once all outputs meet acceptance criteria.