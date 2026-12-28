---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Starting stock**: treat_core, form_core, activate_joint.
- **Standalone targets**: treat_core (no prerequisites), calibrate_bench (no prerequisites), activate_joint (no prerequisites).
- **shape_joint**: Requires activate_joint (output:activate_joint) as a prerequisite.
- **assemble_unit**: Requires form_core (output:form_core) as a prerequisite.
- **product-orion acceptance**: Requires shape_joint, calibrate_bench, tune_unit, package_unit.
- **delivery acceptance**: Requires shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit.
- **package_unit**: Requires calibrate_bench, form_core, treat_core, and assemble_unit.
- **tune_unit**: Requires shape_joint and calibrate_bench.
- **calibrate_bench**: No prerequisites beyond starting_stock.
- **form_core**: Requires treat_core (output:treat_core) as a prerequisite.

## Terminal Acceptance
- **deliver**: Only accepted if package_unit is in available_outputs and all product-orion acceptance criteria are met.
- **finish_work_order**: Accepted if the target output is in available_outputs and no prerequisites are missing.

## Key Observations
- **W11/R10**: Valid path: treat_core → shape_joint → calibrate_bench → tune_unit → form_core → assemble_unit → package_unit → deliver.
- **W11/R14**: calibrate_bench failed due to missing prerequisite (calibrated_fixture), but this is not in starting_stock.
- **W11/R19**: package_unit is mandatory for delivery; missing it leads to rejection.
- **W11/R13**: assemble_unit failed due to missing form_core, even though treat_core was present.
- **W11/R04**: shape_joint requires activate_joint, not treat_core.
- **W11/R06**: calibrate_bench is standalone and can be executed directly.
- **W11/R01**: treat_core is a standalone target with no prerequisites.
