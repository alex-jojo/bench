# Produce Calibrated Fixture Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:calibrate_bench` by directly executing the `calibrate_bench` tool when the `output:activate_joint` is confirmed in starting stock, bypassing intermediate steps.

## Possible Strategies
1. **Direct Execution**: Use the `calibrate_bench` tool directly since `output:activate_joint` is already present in starting stock, satisfying its input requirements.
2. **Verification**: Confirm the tool's output is available via inspection before submission.

## Retrieved Lessons
- **dependency-w12-r06**: Direct execution of `calibrate_bench` is valid when its input (`output:activate_joint`) is present in starting stock.
- **direct-tool-execution**: Execute tools directly without intermediate steps if prerequisites are met.
- **dependency-w12-r14**: Calibration requires proper stock preparation, but this task already satisfies input conditions.

## Execution Checklist
1. **Inspect** the workpiece to confirm `output:activate_joint` is present in starting stock.  
2. **Execute** `calibrate_bench` to produce `output:calibrate_bench`.  
3. **Inspect again** to verify `output:calibrate_bench` is available.  
4. **Submit** using `finish_work_order` to complete the local target.  

## Cautions
- Ensure `output:activate_joint` is confirmed available via inspection before executing `calibrate_bench`.  
- No other prerequisites are listed in the tool description, so avoid unnecessary steps.  
- If `calibrate_bench` fails, check for hidden prerequisites (e.g., missing `treat_core` or `form_core`), but the task states only `output:activate_joint` is present.  
Current observations and environment feedback always override this skill.