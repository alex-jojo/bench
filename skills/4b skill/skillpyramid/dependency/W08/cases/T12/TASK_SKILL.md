# Produce Calibrated Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the calibration process to generate the calibrated fixture output using pre-supplied starting stock components.

## Possible Strategies
Directly use the `calibrate_bench` tool since all required starting stock components (formed core, shaped joint, activated joint, treated core) are already available. No additional processing steps are needed as the calibration tool requires only these inputs.

## Retrieved Lessons
- **sequential-processing-pattern**: Apply sequential tool execution for direct output generation.
- **sequential-assembly-process-for-product-manufacturing**: Finalize with `finish_work_order` after successful calibration.

## Execution Checklist
1. **Check Availability**: Confirm all starting stock components are present (formed core, shaped joint, activated joint, treated core).
2. **Execute Calibration**: Run `calibrate_bench` to produce `output:calibrate_bench`.
3. **Validate Completion**: Use `inspect` to verify the output is generated and all resources are accounted for.
4. **Submit Result**: Use `finish_work_order` to end the work order once the calibrated fixture output is confirmed.

## Cautions
- Ensure no missing prerequisites: All required inputs are already in starting stock.
- Avoid reprocessing completed steps: Only execute `calibrate_bench` once.
- Use `finish_work_order` only after successful calibration and inspection confirmation.

Current observations and environment feedback always override this skill.