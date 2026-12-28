# Calibrated Fixture Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Calibrate the fixture directly when the treated core is pre-supplied in starting stock, avoiding unnecessary processing steps.

## Possible Strategies
- Directly execute the calibration tool (`calibrate_bench`) when the treated core is available in starting stock.
- Confirm the output via inspection before submission.

## Retrieved Lessons
- **product-assembly-workflow**: Calibration is a final step in the assembly sequence when core components are pre-supplied.
- **dependency-w01-r16**: The calibration tool (`calibrate_bench`) directly produces the required output when executed, with no additional prerequisites beyond the treated core.

## Execution Checklist
1. **Verify starting stock**: Confirm `treat_core` is present (already available per task context).
2. **Run calibration tool**: Execute `calibrate_bench` to produce `output:calibrate_bench`.
3. **Inspect outputs**: Use `inspect` to confirm the calibrated fixture output is available and no prerequisites are missing.
4. **Submit for acceptance**: Use `finish_work_order` to submit the calibrated fixture output as the target is met.

## Cautions
- Ensure the treated core is available in starting stock; no additional processing is required for the calibration tool.
- Repeating the calibration tool after completion is invalid, as it is single-use.
- Inspection is mandatory to verify output availability before submission.
- The submission tool (`finish_work_order`) is applicable only when the target output (`output:calibrate_bench`) is confirmed.