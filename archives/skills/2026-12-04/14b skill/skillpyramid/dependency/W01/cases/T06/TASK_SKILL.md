# Calibrated Fixture Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Direct-output-generation for `output:calibrate_bench` when `output:activate_joint` is already present in starting_stock.  

## Possible Strategies  
Directly invoke `calibrate_bench` tool since the required input (activated joint) is already present in starting_stock, bypassing unnecessary intermediate steps. Validate output availability via inspection before submission.  

## Retrieved Lessons  
- **dependency-w01-r06**: Confirmed that `calibrate_bench` generates `output:calibrate_bench` directly when prerequisites are met, with no need for intermediate steps like `form_core` or `assemble_unit`.  
- **dependency-w01-r03**: Input availability checks via inspection are critical before executing processing steps to avoid wasted calls.  
- **sequential-product-assembly-schema**: Output validation sequence ensures all acceptance rules are met before submission, even for simplified workflows.  

## Execution Checklist  
1. Use `inspect` to confirm `output:activate_joint` is present in available_outputs (from starting_stock).  
2. Execute `calibrate_bench` (consumes 1 work unit, 1 call).  
3. Use `inspect` again to verify `output:calibrate_bench` is now available.  
4. Submit via `finish_work_order` (zero work units, zero calls).  

## Cautions  
- Verify no hidden prerequisites for `calibrate_bench` exist beyond the activated joint (e.g., fixture calibration might implicitly require core treatment in other contexts).  
- Confirm work_units >= 1 before executing `calibrate_bench` (resources show 24 available, which is sufficient).  
- Ensure submission tool (`finish_work_order`) matches the target output type (product/local order).  
- Repeating `calibrate_bench` after completion would scrap the workpiece (per "single-use" rule in common_instructions).  

Current observations and environment feedback always override this skill.