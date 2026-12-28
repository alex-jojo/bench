# Product-Luma Assembly Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a product-luma using pre-existing activated joint and treated core outputs, followed by tuning, packaging, and submission to meet delivery acceptance criteria.

## Possible Strategies
1. **Core Processing**: Execute `form_core` to generate the formed core (required for product-luma acceptance).  
2. **Joint Integration**: Use `assemble_unit` to combine the formed core with the pre-existing activated joint.  
3. **Calibration**: Run `calibrate_bench` to ensure fixture readiness.  
4. **Tuning**: Execute `tune_unit` to finalize adjustments.  
5. **Packaging**: Use `package_unit` to prepare the product for delivery.  
6. **Submission**: Submit via `finish_work_order` only when all acceptance rule outputs are validated.  

## Retrieved Lessons
- **product-production-workflow-framework**: Ensures sequential tool use for core, joint, and assembly steps.  
- **dependency-w10-r05**: Confirms `form_core` and `assemble_unit` are essential for product-luma acceptance.  
- **dependency-w10-r08**: Demonstrates component utilization (activated joint, treated core) and critical steps (calibrate_bench, tune_unit).  

## Execution Checklist
- **form_core**: Required to generate the formed core (pre-existing treated core may not suffice for acceptance).  
- **assemble_unit**: Combine formed core and activated joint to create the unit.  
- **calibrate_bench**: Ensure fixture accuracy before tuning.  
- **tune_unit**: Finalize adjustments to the assembled unit.  
- **package_unit**: Prepare the finished product for delivery.  
- **finish_work_order**: Submit only when all required outputs (`form_core`, `assemble_unit`, `tune_unit`, `package_unit`) are present.  

## Cautions
- **Resource Management**: Monitor work units (24 available) and calls (32 remaining) to avoid exhaustion.  
- **Prerequisite Checks**: Ensure `form_core` is completed before `assemble_unit` to meet acceptance rules.  
- **No Redundancy**: Skip unneeded steps (e.g., `calibrate_bench` if pre-calibrated).  
- **Submission Timing**: Use `finish_work_order` only when all outputs in the acceptance rule are validated.  

Current observations and environment feedback always override this skill.