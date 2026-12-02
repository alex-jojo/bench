# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma using pre-existing activated joint and treated core, followed by core processing, joint shaping, and final packaging.

## Possible Strategies
1. **Shape the joint** using the pre-existing activated joint output.  
2. **Assemble the unit** with the treated core and shaped joint.  
3. **Tune the assembled unit** to meet quality specifications.  
4. **Package the finished product** for delivery.  
5. **Submit the packaged product** via `finish_work_order`.

## Retrieved Lessons
- **product-assembly-pattern**: Sequential processing of core, joint, and calibration steps.  
- **structured-sequential-product-assembly**: Step-ordering for core (treated core), joint (shaped joint), and final packaging.  
- **dependency-w09-r08**: Leverage starting stock (activated joint, treated core) to avoid redundant processing.  

## Execution Checklist
1. **Shape the joint**: Run `shape_joint` using the pre-existing `output:activate_joint`.  
2. **Assemble the unit**: Run `assemble_unit` with `output:treat_core` and `output:shape_joint`.  
3. **Tune the unit**: Run `tune_unit` to prepare for packaging.  
4. **Package the unit**: Run `package_unit` to finalize the product.  
5. **Submit the product**: Use `finish_work_order` to end the work order.  

## Cautions
- **Resource Management**: Ensure work units (start: 24) and calls (start: 32) are sufficient for all steps.  
- **Dependency Checks**: Confirm `shape_joint` is executed before `assemble_unit` to avoid missing prerequisites.  
- **No Redundancy**: Do not reprocess already completed outputs (e.g., `output:activate_joint`).  
- **Final Submission**: Only use `finish_work_order` when all required outputs (`assemble_unit`, `tune_unit`, `package_unit`) are present.  

Current observations and environment feedback always override this skill.