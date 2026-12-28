# Calibrate Fixture Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute direct calibration of the fixture when all prerequisite outputs (formed core, shaped joint, activated joint, treated core) are already present in the starting stock.

## Possible Strategies
Run the `calibrate_bench` tool directly, as all required inputs are pre-supplied. No prior processing steps are needed since the starting stock contains all dependencies.

## Retrieved Lessons
- **product-manufacturing-process-workflow**: Confirms that calibration follows assembly in a sequential workflow, but in this case, assembly is not required since starting stock includes shaped joint.
- **dependency-w08-r10**: Highlights that calibration is a required step when starting stock includes shaped joint, activated joint, treated core, and formed core.

## Execution Checklist
1. Confirm all starting stock outputs are present: `output:form_core`, `output:shape_joint`, `output:activate_joint`, `output:treat_core`.
2. Execute `calibrate_bench` to produce `output:calibrate_bench`.
3. Submit via `finish_work_order` when the calibrated fixture output is generated.

## Cautions
- Ensure no missing prerequisites: If any starting stock output is absent, the calibration step will fail.
- Calibration requires all starting stock outputs to be present; no reprocessing of pre-supplied items is allowed.
- Use `finish_work_order` only when the calibrated fixture output is successfully generated.

Current observations and environment feedback always override this skill.