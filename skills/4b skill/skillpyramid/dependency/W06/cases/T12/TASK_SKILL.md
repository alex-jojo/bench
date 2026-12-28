# Product-Vela Assembly and Packaging

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble and package a product-vela using the provided starting stock (activated joint and treated core) and required tools, ensuring all intermediate outputs meet acceptance criteria before submission.

## Possible Strategies
1. **Joint Shaping**: Execute `shape_joint` to process the activated joint (already available in starting stock).  
2. **Unit Assembly**: Run `assemble_unit` to integrate the treated core and shaped joint.  
3. **Tuning**: Apply `tune_unit` to finalize adjustments.  
4. **Packaging**: Use `package_unit` to prepare the product for delivery.  
5. **Submission**: Submit via `finish_work_order` only when all acceptance rule outputs are confirmed in `available_outputs`.

## Retrieved Lessons
- **product-assembly-process**: Sequential tool execution (core → joint → assembly → tuning → packaging) ensures compliance with acceptance rules.  
- **dependency-w06-r18**: Validate starting stock (treated core, activated joint) and avoid redundant steps.  
- **dependency-w06-r03**: Confirm `activate_joint` is already available, eliminating the need for reprocessing.  

## Execution Checklist
- **Shape Joint**: Run `shape_joint` (requires `activate_joint` from starting stock).  
- **Assemble Unit**: Execute `assemble_unit` (requires `treat_core` from starting stock and `shape_joint` output).  
- **Tune Unit**: Run `tune_unit` (no prerequisites explicitly listed in starting stock).  
- **Package Unit**: Execute `package_unit` (requires `treat_core` and `assemble_unit` outputs).  
- **Submit**: Use `finish_work_order` only when `package_unit` is confirmed in `available_outputs`.  

## Cautions
- **Prerequisite Check**: Ensure `shape_joint` and `assemble_unit` are completed before proceeding to `tune_unit` and `package_unit`.  
- **Work Unit Limits**: Each tool costs 1 work unit; prioritize steps with no dependencies to avoid resource exhaustion.  
- **Submission Validity**: Only submit when all required outputs (`package_unit`) are present in `available_outputs`.  

Current observations and environment feedback always override this skill.