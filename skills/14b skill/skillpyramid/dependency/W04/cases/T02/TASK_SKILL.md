# Tuning-Station Output Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Direct-output-generation for producing `output:tune_unit` when starting_stock is empty and no prior processing steps are required.  

## Possible Strategies  
1. Execute `tune_unit` directly to generate the required output, as no prerequisites are indicated in the starting_stock.  
2. Verify output availability via `inspect` before submission.  
3. Submit using `finish_work_order` once the target output is confirmed.  

## Retrieved Lessons  
- **dependency-w04-r07**: Confirmed that `tune_unit` can be executed directly if `output:calibrate_bench` is already available. However, in this case, starting_stock is empty, so this dependency is not enforced.  
- **dependency-w04-r15**: Indicates that prior steps (e.g., `form_core`, `assemble_unit`) may be required in some contexts, but this trajectory shows they are not mandatory for `tune_unit` when starting_stock is empty.  
- **product-assembly-workflow**: Suggests standalone tuning operations may be valid if prerequisites are not explicitly required.  

## Execution Checklist  
1. **Check work units**: Ensure at least 1 work unit is available (initial: 24 units).  
2. **Execute `tune_unit`**: Run the tuning station to produce `output:tune_unit`.  
3. **Inspect**: Use `inspect` to confirm `output:tune_unit` is in `available_outputs`.  
4. **Submit**: Use `finish_work_order` to submit the workpiece.  

## Cautions  
- **Prerequisite uncertainty**: If `tune_unit` requires unlisted prerequisites (e.g., `calibrate_bench`), this skill may fail. Verify via `inspect` if outputs are missing.  
- **Work unit constraints**: Ensure sufficient work units remain after execution.  
- **Single-use processing**: Repeating `tune_unit` will scrap the workpiece. Always confirm output availability before submission.  

Current observations and environment feedback always override this skill.