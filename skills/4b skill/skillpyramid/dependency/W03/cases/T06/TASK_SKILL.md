# Product Assembly with Starting Stock Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product using pre-supplied components (treated core, calibrated fixture, tuning-station) and execute required processing steps to meet delivery requirements.

## Possible Strategies
1. **Prerequisite Validation**: Confirm pre-supplied outputs (treated core, calibrated fixture, tuning-station) are available.  
2. **Sequential Processing**: Execute required steps in order: `activate_joint`, `shape_joint`, `assemble_unit`, `package_unit`.  
3. **Final Submission**: Validate all outputs and use `deliver` to submit the product.  

## Retrieved Lessons
- **product-assembly-workflow-with-prerequisite-validation**: Validate starting stock before processing.  
- **sequential-assembly-validation-workflow**: Execute steps in sequence, ensuring inputs are available.  
- **dependency-w03-r08**: Use `activate_joint`, `shape_joint`, `assemble_unit`, and `package_unit` in order.  

## Execution Checklist
1. **Check Starting Stock**: Confirm `treat_core`, `calibrate_bench`, and `tune_unit` are present.  
2. **Run activate_joint**: Produce `output:activate_joint` (required for subsequent steps).  
3. **Run shape_joint**: Produce `output:shape_joint` (required for assembly).  
4. **Run assemble_unit**: Combine components into the assembled unit.  
5. **Run package_unit**: Package the assembled unit for delivery.  
6. **Submit for Delivery**: Use `deliver` to finalize the product.  

## Cautions
- Do not repeat processing steps already performed (e.g., `activate_joint` after step 2).  
- Verify all required inputs are present before proceeding.  
- If any step fails, the workpiece is scrapped.  
- The `calibrate_bench` output is pre-supplied but not used in this workflow.  
- Skip `tune_unit` if its output is already in starting stock (as per dependency-w03-r07).  

Current observations and environment feedback always override this skill.