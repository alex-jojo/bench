---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- For product-luma acceptance: execute shape_joint → treat_core → form_core → assemble_unit. All five outputs (assemble_unit, form_core, activate_joint, shape_joint, treat_core) must be present in available_outputs.
- For target output:calibrate_bench, directly execute calibrate_bench.
- For target output:tune_unit, directly execute tune_unit without requiring calibrate_bench.
- For delivered target: execute package_unit after assemble_unit is completed.
- assemble_unit requires form_core; form_core requires treat_core; shape_joint requires form_core and treat_core.
- package_unit requires assemble_unit to be completed.

## Acceptance Rules
- product-luma: must have assemble_unit, form_core, activate_joint, shape_joint, treat_core.
- deliver: must have package_unit.

## Prerequisites
- form_core requires treat_core.
- assemble_unit requires form_core.
- shape_joint requires form_core and treat_core.
- package_unit requires assemble_unit.

## Terminal Acceptance
- deliver: package_unit must be in available_outputs.
- finish_work_order: all target outputs must be present in available_outputs.

## Exceptions
- treat_core and form_core in starting_stock do not require processing if not part of target acceptance rules.
- tune_unit can be executed directly without calibrate_bench if not required by target.
