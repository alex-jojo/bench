# Calibrate Bench Output Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Direct-output-generation for the calibrated fixture output (`output:calibrate_bench`) using minimal calls and work units.  

## Possible Strategies  
Execute `calibrate_bench` directly since the starting stock includes required preconditions (`output:treat_core` and `output:activate_joint`), and no intermediate steps are mandated by the tool’s description.  

## Retrieved Lessons  
- **dependency-w07-r06**: Confirmed that `calibrate_bench` may require `shape_joint` and `assemble_unit` in some contexts, but this case explicitly provides preconditions that bypass such steps.  
- **dependency-w07-r03**: Validated direct execution of tools when prerequisites are met, as seen with `activate_joint`.  

## Execution Checklist  
1. **Verify Starting Stock**: Confirm `output:treat_core` and `output:activate_joint` are present (per initial observation).  
2. **Execute `calibrate_bench`**: Run the tool to produce `output:calibrate_bench`.  
3. **Inspect**: Use `inspect` to confirm `output:calibrate_bench` is in `available_outputs` and no errors occurred.  
4. **Submit**: Use `finish_work_order` to submit the completed output.  

## Cautions  
- If `calibrate_bench` implicitly requires unlisted prerequisites (e.g., `shape_joint` or `assemble_unit`), this workflow will fail. Verify via `inspect` after execution.  
- Ensure sufficient work units (24 available) and remaining calls (32) to complete the task.  

Current observations and environment feedback always override this skill.