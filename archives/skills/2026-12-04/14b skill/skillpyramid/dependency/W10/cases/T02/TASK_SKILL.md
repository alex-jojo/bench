# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-product-assembly for product-luma requiring specific core formation, joint processing, unit assembly, tuning, packaging, and final submission

## Possible Strategies
Follow sequential processing of core formation and treatment, joint shaping and activation, unit assembly, tuning, packaging, and final inspection before submission using the finish_work_order tool

## Retrieved Lessons
- core-formation-and-assembly-prerequisites: Establishes foundational core processing sequence (form_core → assemble_unit)
- dependency-w10-r05: Confirms product-luma requires foundational form_core and assemble_unit for submission
- dependency-w10-r08: Highlights delivery workflow prerequisites including activate_joint, shape_joint, calibrate_bench, tune_unit, package_unit
- dependency-w10-r20: Indicates treat_core, calibrate_bench, and tune_unit are necessary for delivery progression

## Execution Checklist
1. Confirm starting_stock has no prior processing outputs
2. Execute form_core to produce output:form_core
3. Execute treat_core to produce output:treat_core
4. Execute shape_joint to produce output:shape_joint
5. Execute activate_joint to produce output:activate_joint
6. Execute assemble_unit to produce output:assemble_unit
7. Execute tune_unit to produce output:tune_unit
8. Execute package_unit to produce output:package_unit
9. Run inspect to verify all required outputs are available
10. Submit via finish_work_order when all required outputs are confirmed

## Cautions
- Avoid repeating operations after initial execution (will scrap workpiece)
- Monitor work_units to prevent premature resource exhaustion (24 units available)
- Verify output dependencies before proceeding to subsequent steps
- Maintain order of operations to meet product qualification requirements
- If deliver tool is mistakenly used, it may reject incomplete output sets
- Some retrieved skills suggest product-luma may only require form_core and assemble_unit, but this workflow follows framework's comprehensive success criteria

Current observations and environment feedback always override this skill.