# Product-Luma Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by sequentially executing required processing steps using pre-existing core and joint components from starting_stock.

## Possible Strategies
1. Confirm availability of prerequisite outputs: form_core, calibrate_bench, treat_core, activate_joint
2. Execute tune_unit to produce tuning-station output
3. Perform assemble_unit to create assembly-station output
4. Run package_unit for final product preparation
5. Submit via finish_work_order

## Retrieved Lessons
- dependency-w04-r19: Core and joint processing sequence for product-luma requires assemble_unit and package_unit
- product-assembly-workflow: Standardized sequential processing with prerequisite dependencies
- dependency-w04-r10: Sequential processing for product delivery requires assemble_unit and package_unit

## Execution Checklist
1. Confirm form_core, calibrate_bench, treat_core, and activate_joint are available (starting_stock)
2. Execute `tune_unit` (cost: 1 work unit, 1 call)
3. Execute `assemble_unit` (cost: 1 work unit, 1 call)
4. Execute `package_unit` (cost: 1 work unit, 1 call)
5. Use `finish_work_order` for submission (cost: 0 work units, 0 calls)

## Cautions
- Ensure all prerequisite outputs are confirmed before processing
- Avoid repeating completed operations (e.g., treat_core/form_core already present)
- Monitor remaining work_units (24 available) and calls (32 available)
- Submission via `finish_work_order` requires all outputs in product-luma acceptance rule
Current observations and environment feedback always override this skill.