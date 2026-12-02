# Calibrated Fixture Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the calibrated fixture output directly when the treated core is already present in the starting stock, minimizing unnecessary processing steps.

## Possible Strategies
1. **Direct Calibration**: Use the `calibrate_bench` tool since the treated core is already available as input.
2. **Immediate Submission**: Submit the calibrated fixture output via `finish_work_order` once production is complete.

## Retrieved Lessons
- **sequential-tool-based-product-validation-framework**: Direct tool usage is valid when required inputs (e.g., treated core) are pre-present.
- **product-acceptance-processing-pipeline**: Output submission must occur via `finish_work_order` after successful processing.

## Execution Checklist
1. **Run Calibration**: Execute `calibrate_bench` to produce `output:calibrate_bench` (no prior steps required due to pre-existing treated core).
2. **Submit Output**: Use `finish_work_order` to submit the calibrated fixture output, fulfilling the work order target.

## Cautions
- Avoid redundant processing (e.g., `form_core`, `treat_core`) since the treated core is already in starting stock.
- Ensure no missing prerequisites for `calibrate_bench` (e.g., treated core is explicitly present).
- If `inspect` reveals incomplete steps, re-evaluate dependency rules but prioritize direct calibration when inputs are available.

Current observations and environment feedback always override this skill.