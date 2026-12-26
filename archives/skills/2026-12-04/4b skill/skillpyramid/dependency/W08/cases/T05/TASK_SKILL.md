# Run Calibrate Bench for Fixture

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the calibrate_bench tool to produce the calibrated fixture output when the treated core and activated joint are pre-supplied.

## Possible Strategies
- Directly use the calibrate_bench tool since its output is the required target.
- No additional processing steps are needed as prerequisites are already available.

## Retrieved Lessons
- **sequential-processing-pattern**: Single-step calibration workflow when prerequisites are met.
- **sequential-assembly-process-for-product-manufacturing**: Direct output submission via finish_work_order after calibration.

## Execution Checklist
1. **Run calibrate_bench** to produce the calibrated fixture output.  
   - This tool requires the treated core and activated joint from starting stock.  
   - No additional inputs or processing steps are needed.  
2. **Submit via finish_work_order** to end the work order once the calibrated fixture output is generated.  

## Cautions
- Ensure the calibrate_bench tool is selected directly, as no intermediate steps (e.g., form_core, assemble_unit) are required.  
- Verify that the calibrated fixture output is present in available_outputs before submission.  
- Do not attempt to reprocess已完成 operations or use unrelated tools like inspect or package_unit.  

Current observations and environment feedback always override this skill.