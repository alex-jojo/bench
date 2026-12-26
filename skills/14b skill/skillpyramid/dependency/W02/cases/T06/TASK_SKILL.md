# Calibrate Fixture with Prerequisite Check  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Direct production of the calibrated fixture output (`output:calibrate_bench`) while ensuring no unmet prerequisites exist, preventing workpiece scrapping.  

## Possible Strategies  
1. Use `inspect` to verify available outputs and resources.  
2. Execute `calibrate_bench` directly if no prerequisites are required (as per tool definition).  
3. Submit via `finish_work_order` after verification.  

## Retrieved Lessons  
- **dependency-w02-r06**: Emphasizes prerequisite validation before calibration, even if no prior processing is listed.  
- **process-with-prerequisite-validation**: Highlights the risk of irreversible failure from unvalidated steps, though no explicit `validate-prerequisites` tool exists in this environment.  

## Execution Checklist  
1. **Inspect** to confirm `available_outputs` and remaining work units (≥1).  
   - Ensure no conflicting outputs exist.  
2. **Execute `calibrate_bench`** directly if tool requires no inputs (as per its definition).  
   - Consume 1 work unit and 1 call.  
3. **Inspect again** to confirm `output:calibrate_bench` is available.  
4. **Submit** via `finish_work_order` after verification.  

## Cautions  
- Ensure `calibrate_bench` has no hidden prerequisites not listed in its tool definition.  
- Repeating operations after failure will permanently scrap the workpiece.  
- If `inspect` reveals unmet dependencies, do not proceed with `calibrate_bench`.  

Current observations and environment feedback always override this skill.