# Product Delivery Workflow with Core Treatment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by leveraging pre-existing treated_core and formed_core outputs, following a validated workflow to minimize calls and work units.

## Possible Strategies
1. **Shape Joint**: Use the joint-shaping station to generate `output:shape_joint` (required for calibration and assembly).  
2. **Calibrate Bench**: Ensure the shaped joint is available to produce `output:calibrate_bench`.  
3. **Assemble Unit**: Combine `form_core` and `treat_core` (already present) to create `output:assemble_unit`.  
4. **Tune Unit**: Refine the assembled unit to produce `output:tune_unit`.  
5. **Package Unit**: Prepare the tuned unit for delivery via `output:package_unit`.  
6. **Deliver**: Submit the final product using the `deliver` tool.  

## Retrieved Lessons
- **Dependency-w09-r13**: `assemble_unit` requires `form_core` and `treat_core` (both present in starting_stock).  
- **Dependency-w09-r08**: Delivery requires sequential processing of `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, and `package_unit`.  
- **Treat-core-operation**: `treat_core` is already completed, so no additional steps are needed for core treatment.  

## Execution Checklist
- **Shape Joint**: Run `shape_joint` to generate `output:shape_joint`.  
- **Calibrate Bench**: Run `calibrate_bench` after confirming `output:shape_joint` is available.  
- **Assemble Unit**: Run `assemble_unit` using `form_core` and `treat_core` (no additional prerequisites).  
- **Tune Unit**: Run `tune_unit` after `assemble_unit` completes.  
- **Package Unit**: Run `package_unit` after `tune_unit` completes.  
- **Deliver**: Use `deliver` to submit the final product once all outputs are available.  

## Cautions
- **Work Unit Limit**: Total work units used: 5 (shape_joint, calibrate_bench, assemble_unit, tune_unit, package_unit). Remaining work units: 19.  
- **Order Sensitivity**: Reordering steps (e.g., skipping `shape_joint`) may fail due to missing prerequisites.  
- **Single-Use Constraint**: Repeating any tool after success scraps the workpiece.  
- **Submission Tool**: Use `deliver` for delivery acceptance; `finish_work_order` is not required here.  

Current observations and environment feedback always override this skill.