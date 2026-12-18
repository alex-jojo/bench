# Produce Product-Luma Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by sequentially executing core/joint processing steps using pre-existing treated_core and activated_joint from starting_stock.

## Possible Strategies
1. Execute form_core to produce formed_core from treated_core (pre-present in starting_stock)
2. Shape joint using activated_joint (pre-present) to produce shaped_joint
3. Assemble unit using formed_core and shaped_joint
4. Calibrate bench to produce calibrated_fixture
5. Tune unit using calibrated_fixture
6. Package unit to produce packaged_unit
7. Validate all required outputs through inspection
8. Submit final product via finish_work_order

## Retrieved Lessons
- **direct-core-formation**: Use form_core directly when treated_core is present in starting_stock
- **dependency-w10-r06**: Requires shape_joint → assemble_unit sequence with calibrate_bench
- **dependency-w10-r19**: Mandates output validation before submission using finish_work_order

## Execution Checklist
1. Confirm treated_core and activated_joint are present in starting_stock
2. Execute `form_core` to produce formed_core (1 work unit)
3. Execute `shape_joint` to produce shaped_joint (1 work unit)
4. Execute `assemble_unit` with formed_core and shaped_joint (1 work unit)
5. Execute `calibrate_bench` (1 work unit)
6. Execute `tune_unit` with calibrated_fixture (1 work unit)
7. Execute `package_unit` (1 work unit)
8. Inspect available_outputs to verify all required outputs are present
9. Submit via `finish_work_order` when all acceptance criteria are met (0 work units)

## Cautions
- Requires exactly 6 work units for core processing steps
- Must complete all 6 operational steps before submission
- Inspection is critical to avoid premature submission
- Work units are consumed per tool execution
- Starting_stock contains treated_core and activated_joint but not intermediate outputs
Current observations and environment feedback always override this skill.