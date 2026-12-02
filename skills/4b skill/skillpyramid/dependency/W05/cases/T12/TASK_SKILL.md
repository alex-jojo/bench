# Produce Qualified Product-Vela

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-vela by completing missing processing steps using pre-supplied activated joint and treated core, ensuring all required outputs are met.

## Possible Strategies
1. **Form Core**: Use the pre-supplied treated core to generate the formed core output.  
2. **Calibrate Bench**: Ensure calibrated fixture is available for assembly.  
3. **Shape Joint**: Leverage the pre-supplied activated joint for joint shaping.  
4. **Assemble Unit**: Combine formed core, shaped joint, and calibrated fixture with treated core.  
5. **Tune Unit**: Finalize unit alignment.  
6. **Package Unit**: Prepare the assembled unit for delivery.  
7. **Submit**: Use `finish_work_order` to complete the work order.  

## Retrieved Lessons
- **dependency-w05-r09**: Requires sequential processing of `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit`.  
- **dependency-w05-r10**: `assemble_unit` needs calibrated fixture (from `calibrate_bench`) and activated joint (from starting stock).  
- **dependency-w05-r14**: `assemble_unit` requires all four inputs (`treat_core`, `form_core`, `calibrate_bench`, `activate_joint`).  

## Execution Checklist
1. **Form Core**: Run `form_core` to generate `output:form_core` (requires `treat_core` from starting stock).  
2. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench`.  
3. **Shape Joint**: Run `shape_joint` to generate `output:shape_joint` (requires `activate_joint` from starting stock).  
4. **Assemble Unit**: Run `assemble_unit` to produce `output:assemble_unit` (requires `form_core`, `shape_joint`, `treat_core`, and `calibrate_bench`).  
5. **Tune Unit**: Run `tune_unit` to finalize unit alignment.  
6. **Package Unit**: Run `package_unit` to generate `output:package_unit`.  
7. **Submit**: Use `finish_work_order` to submit the completed product-vela.  

## Cautions
- **Resource Constraints**: Track work_units carefully; each processing step consumes one.  
- **Order Sensitivity**: `assemble_unit` requires `calibrate_bench` to be completed before execution.  
- **Prerequisite Checks**: Always verify available_outputs before proceeding to avoid irreversible failures.  
- **Submission**: Use `finish_work_order` instead of `deliver` as per the task’s submission_tool specification.  

Current observations and environment feedback always override this skill.