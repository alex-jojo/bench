# Tuning-Station Output Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product-assembly task to generate the tuning-station output (`output:tune_unit`) using minimal steps when prerequisites are already present in the starting stock.  

## Possible Strategies  
1. **Direct Execution**: If `output:tune_unit` can be generated directly from the starting stock (e.g., `output:activate_joint`, `output:treat_core`, `output:form_core`), execute `tune_unit` without intermediate steps.  
2. **Minimal Prerequisite Validation**: Use `inspect` to confirm all required inputs for `tune_unit` are available in `available_outputs`.  

## Retrieved Lessons  
- **dependency-w09-r07** ("Tuning-Station Output Production"): Confirms that `activate_joint → shape_joint → calibrate_bench → tune_unit` is a valid sequence. However, this task’s starting stock already includes `output:activate_joint` and `output:treat_core`, which may bypass earlier steps.  
- **dependency-w09-r15** ("Tuning-Station Output Prerequisites"): Highlights that even with `activate_joint`, `shape_joint`, `calibrate_bench`, and `form_core`, `tune_unit` may fail due to unmet prerequisites. This reinforces the need for `inspect` before executing `tune_unit`.  

## Execution Checklist  
1. **Inspect**: Use `inspect` to confirm `available_outputs` includes all prerequisites for `tune_unit`.  
   - If `output:tune_unit` is already present, submit via `finish_work_order`.  
   - If not, proceed to Step 2.  
2. **Execute `tune_unit`**: Run the tuning station to produce `output:tune_unit`.  
   - Ensure `work_units` ≥ 1 (costs 1 work unit).  
3. **Submit**: Use `finish_work_order` to submit the completed product.  

## Cautions  
- **Hidden Prerequisites**: Even if `output:activate_joint` and `output:treat_core` are present, `tune_unit` may require additional unlisted inputs (e.g., `output:shape_joint` or `output:calibrate_bench`). Always validate via `inspect` before executing `tune_unit`.  
- **Work Unit Constraints**: Ensure sufficient `work_units` (≥ 1) for `tune_unit`. If `work_units` are exhausted, the operation will fail.  
- **Order Dependency**: If `tune_unit` depends on steps like `shape_joint` or `calibrate_bench`, these must be executed first. This skill assumes they are not required, but this must be validated per environment feedback.  

Current observations and environment feedback always override this skill.