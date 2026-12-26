# Tuning-Station Output Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-output-production: Generate the `output:tune_unit` by executing the tuning station, leveraging pre-existing `output:treat_core` and `output:form_core` in starting stock while avoiding redundant operations.  

## Possible Strategies  
1. **Direct Execution**: Use the `tune_unit` tool to produce the required output, assuming prerequisites are already met via starting stock.  
2. **Prerequisite Verification**: Confirm dependencies (e.g., `calibrate_bench`) via inspection before executing `tune_unit` to avoid failures (as seen in dependency-w10-r16).  
3. **Sequential Workflow**: Follow the observed path from dependency-w10-r07 (`activate_joint → shape_joint → calibrate_bench → tune_unit`) if missing prerequisites are detected.  

## Retrieved Lessons  
- **dependency-w10-r07**: Confirmed that `output:tune_unit` can be produced directly if prerequisites like `calibrate_bench` are completed.  
- **dependency-w10-r16**: Highlighted that `tune_unit` may fail if prerequisites (e.g., `calibrate_bench`) are unmet, even with `form_core` and `shape_joint`.  
- **manufacturing-workflow-sequential-processing**: Emphasizes verifying dependencies and executing operations in sequence to avoid scrapping the workpiece.  

## Execution Checklist  
1. **Inspect** to confirm available outputs and remaining work units.  
   - Check if `output:calibrate_bench` is already present (from starting_stock or prior steps).  
   - Ensure `output:treat_core` and `output:form_core` are available (as per task_instruction).  
2. **If missing prerequisites**:  
   - Execute `calibrate_bench` to produce `output:calibrate_bench` (if not already present).  
   - Avoid repeating operations that would scrap the workpiece.  
3. **Execute `tune_unit`** to generate the required output.  
   - Use `tune_unit` only if all prerequisites are satisfied.  
4. **Verify** via inspection that `output:tune_unit` is available.  
5. **Submit** using `finish_work_order` to complete the work order.  

## Cautions  
- Do not repeat operations like `form_core` or `treat_core` (already present in starting_stock).  
- Ensure `calibrate_bench` is completed before `tune_unit` to avoid "missing_processing_prerequisite" errors (as seen in dependency-w10-r16).  
- If `tune_unit` fails, inspect for unresolved dependencies and adjust the sequence (e.g., add `calibrate_bench`).  
- Work units (24 available) are sufficient, but avoid unnecessary steps to conserve resources.  

Current observations and environment feedback always override this skill.