# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble, tune, and deliver a qualified product using pre-supplied core and joint components.

## Possible Strategies
1. **Assemble Unit**: Use the pre-supplied formed core and shaped joint to complete the assembly.  
2. **Tune Unit**: Adjust the assembled unit to meet qualification criteria.  
3. **Package Unit**: Prepare the finished product for delivery.  
4. **Submit for Delivery**: Use the `deliver` tool to finalize the order.  

## Retrieved Lessons
- **sequential-core-assembly-pattern**: Core components (formed core, shaped joint) are pre-supplied, so assembly can proceed directly.  
- **dependency-w02-r18**: Ensure all required outputs for delivery are generated (assemble_unit, tune_unit, package_unit).  
- **dependency-w02-r04**: Prerequisite checks are already satisfied (activated joint and shaped joint are available).  

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` to combine the formed core and shaped joint.  
2. **Tune Unit**: Execute `tune_unit` to finalize the unit’s functionality.  
3. **Package Unit**: Use `package_unit` to prepare the product for delivery.  
4. **Submit for Delivery**: Use `deliver` when the product meets the target criteria.  

## Cautions
- Avoid redundant processing (e.g., re-running `form_core` or `shape_joint`).  
- Monitor work units (3 required for assembly, tuning, and packaging).  
- Verify all outputs (assemble_unit, tune_unit, package_unit) are present before submission.  
- If `deliver` fails, recheck acceptance rules and ensure no missing steps.  

Current observations and environment feedback always override this skill.