# Calibrate Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To produce the calibrated fixture output (`output:calibrate_bench`) by sequentially executing the required processing steps, ensuring all prerequisites are met.

## Possible Strategies
1. **Run form_core** to generate the formed core output (`output:form_core`) using the available treated core from starting stock.
2. **Run calibrate_bench** to produce the calibrated fixture output, relying on the formed core and activated joint (already present in starting stock).
3. **Submit the result** via `finish_work_order` to complete the work order.

## Retrieved Lessons
- The `calibrate_bench` tool requires the `form_core` output as a prerequisite, which must be generated first (as confirmed by dependency-w07-r06 and assembly-driven-manufacturing skills).
- The starting stock provides the activated joint (`output:activate_joint`) and treated core, but `form_core` must be explicitly executed to generate the required input for calibration.
- The `finish_work_order` tool is applicable once the calibrated fixture output is produced, as per the task's acceptance rules.

## Execution Checklist
1. **Check available resources**: Ensure work units (24) and release candidates (1) are sufficient for the required steps.
2. **Run form_core**: 
   - Input: `output:treat_core` (available in starting stock).
   - Output: `output:form_core`.
3. **Run calibrate_bench**: 
   - Inputs: `output:form_core` (from step 2) and `output:activate_joint` (available in starting stock).
   - Output: `output:calibrate_bench`.
4. **Submit via finish_work_order**: 
   - Confirm `output:calibrate_bench` is available and meets the task's acceptance criteria.

## Cautions
- **Missing prerequisites**: If `form_core` is not completed before `calibrate_bench`, the calibration step will fail immediately.
- **Work unit constraints**: Ensure sufficient work units are available for each step (e.g., 1 unit for `form_core`, 1 for `calibrate_bench`).
- **Order dependency**: `form_core` must precede `calibrate_bench` to satisfy the tool's input requirements.
- **Submission validation**: Only use `finish_work_order` after confirming the calibrated fixture output is fully generated and accepted.

Current observations and environment feedback always override this skill.