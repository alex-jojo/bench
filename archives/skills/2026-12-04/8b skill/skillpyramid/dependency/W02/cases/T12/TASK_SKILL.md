# Product-Luma Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by executing required processing steps in sequential order, leveraging pre-prepared core and joint components from starting stock.

## Possible Strategies
1. Validate availability of pre-prepared components: form_core, activate_joint, calibrate_bench, treat_core
2. Execute required processing steps in dependency order: shape_joint → assemble_unit
3. Submit completed product using finish_work_order

## Retrieved Lessons
- **dependency-w02-r05**: Product-Luma requires sequential processing of form_core → activate_joint → shape_joint → calibrate_bench → assemble_unit
- **dependency-w02-r08**: Delivery workflow confirms shape_joint and assemble_unit are critical for product qualification
- **dependency-w02-r04**: Direct shaping from activate_joint is valid when pre-prepared

## Execution Checklist
- Confirm shape_joint is not yet available (required for product-luma)
- Execute `shape_joint` using pre-existing activate_joint from starting_stock
- Confirm assemble_unit is not yet available (required for final assembly)
- Execute `assemble_unit` using pre-existing calibrate_bench from starting_stock
- Use `finish_work_order` to submit product-luma when all required outputs are available

## Cautions
- Ensure no missing prerequisites before processing (e.g., shape_joint requires activate_joint)
- Avoid redundant operations (e.g., treat_core is already in starting_stock)
- Monitor work unit consumption (2 units required for shape_joint and assemble_unit)
- Submit only when all required outputs are available to prevent rejection
- Do not perform package_unit or tune_unit as they are not required for product-luma

Current observations and environment feedback always override this skill.