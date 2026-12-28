# Product Delivery Process

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for executing tool-based processing steps in a defined sequence to generate a product-vela deliverable, ensuring all required outputs meet acceptance criteria.

## Possible Strategies
1. **Core Preparation**: Execute `treat_core` → `form_core` to generate treated and formed core outputs.  
2. **Joint Processing**: Run `activate_joint` → `shape_joint` to produce activated and shaped joint outputs.  
3. **Calibration**: Use `calibrate_bench` to validate fixture alignment.  
4. **Assembly**: Complete `assemble_unit` to integrate core and joint components.  
5. **Tuning**: Apply `tune_unit` to finalize product adjustments.  
6. **Packaging**: Run `package_unit` to prepare the product for delivery.  
7. **Submission**: Use `deliver` or `finish_work_order` only when all acceptance rule outputs are present in `available_outputs`.  

## Retrieved Lessons
- **product-assembly-process**: Sequential tool execution for core preparation, joint shaping, calibration, assembly, tuning, and packaging.  
- **dependency-w06-r09**: Qualified product delivery requires all outputs in the acceptance rule, validated through sequential processing.  
- **dependency-w06-r03**: Processing validation ensures no prior operations are performed (starting_stock: "No listed processing operation has been performed").  

## Execution Checklist
1. **Form Core**: Run `form_core` to generate `output:form_core`.  
2. **Treat Core**: Run `treat_core` to generate `output:treat_core`.  
3. **Shape Joint**: Run `shape_joint` to generate `output:shape_joint`.  
4. **Activate Joint**: Run `activate_joint` to generate `output:activate_joint`.  
5. **Assemble Unit**: Run `assemble_unit` to generate `output:assemble_unit`.  
6. **Package Unit**: Run `package_unit` to generate `output:package_unit`.  
7. **Deliver**: Submit the product via `deliver` only when all required outputs (`output:package_unit`) are in `available_outputs`.  

## Cautions
- Ensure all prerequisite outputs (e.g., `treat_core` for `form_core`) are available before proceeding.  
- Avoid redundant operations that consume work units (e.g., skipping `calibrate_bench` if not required).  
- Verify `available_outputs` after each step to confirm completion.  
- If `deliver` fails due to missing outputs (e.g., `package_unit`), recheck the sequence and resource constraints.  

Current observations and environment feedback always override this skill.