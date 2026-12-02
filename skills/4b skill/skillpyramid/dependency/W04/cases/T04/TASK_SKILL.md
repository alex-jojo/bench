# Sequential Toolchain Execution for Product-Luma

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute core-processing steps in order: shape the joint, activate it, assemble the unit, tune it, and package the final product. Leverage pre-existing treated core output to minimize redundant processing.

## Possible Strategies
1. **Shape the joint** using the `shape_joint` tool to generate `output:shape_joint`.
2. **Activate the joint** via `activate_joint` to produce `output:activate_joint`.
3. **Assemble the unit** with `assemble_unit` to create `output:assemble_unit`.
4. **Tune the unit** using `tune_unit` to generate `output:tune_unit`.
5. **Package the product** via `package_unit` to produce `output:package_unit`.
6. **Submit** the completed product via `finish_work_order` when all acceptance rule outputs are met.

## Retrieved Lessons
- **sequential-toolchain-execution-for-product-completion**: Workflow ordering requires sequential execution of core steps (shape → activate → assemble → tune → package).
- **dependency-w04-r19**: Product-luma requires all outputs in its acceptance rule (e.g., `assemble_unit`, `package_unit` are critical).
- **dependency-w04-r03**: Core-activation sequence (treat_core → form_core → activate_joint) is validated when outputs are fully met.

## Execution Checklist
1. **Shape the joint**: Run `shape_joint` to produce `output:shape_joint`.  
2. **Activate the joint**: Run `activate_joint` to produce `output:activate_joint`.  
3. **Assemble the unit**: Run `assemble_unit` to produce `output:assemble_unit`.  
4. **Tune the unit**: Run `tune_unit` to produce `output:tune_unit`.  
5. **Package the product**: Run `package_unit` to produce `output:package_unit`.  
6. **Submit**: Use `finish_work_order` to submit the product when all required outputs are confirmed via `inspect`.

## Cautions
- **Prerequisite Check**: Ensure `output:shape_joint` is available before `activate_joint`, and all intermediate outputs are validated via `inspect`.  
- **Resource Management**: Monitor work units (start with 24) and remaining calls (start with 32) to avoid exhaustion.  
- **No Repeats**: Skipping or repeating steps (e.g., `calibrate_bench`) is unnecessary if starting_stock already includes required outputs.  
- **Acceptance Rule Compliance**: All outputs in the acceptance rule (`product-luma`) must be present in `available_outputs` before submission.  

Current observations and environment feedback always override this skill.