---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Starting stock**: calibrate_bench (starting_stock), treat_core (starting_stock), form_core (starting_stock), activated_joint (starting_stock), shaped_joint (starting_stock), assembled_unit (starting_stock), packaged_unit (starting_stock)
- **Target acceptance**: finish_work_order requires treat_core, form_core, activate_joint, shape_joint, assemble_unit, package_unit
- **Product-solis acceptance**: requires treat_core, form_core, activate_joint, shape_joint
- **Product-luma acceptance**: requires treat_core, form_core, activate_joint, shape_joint, assemble_unit, package_unit
- **tune_unit**: requires calibrate_bench (if not in starting_stock)
- **shape_joint**: required for activate_joint and assemble_unit
- **assemble_unit**: requires shape_joint
- **package_unit**: requires assemble_unit
- **calibrate_bench**: required if calibrated_fixture not in starting_stock

## Key Observations
- **W04/R03**: All three outputs (treat_core, form_core, activate_joint) are required for finish_work_order
- **W04/R04**: Product-solis requires shape_joint in addition to treat_core, form_core, activate_joint
- **W04/R05**: Product-luma requires assemble_unit and package_unit
- **W04/R07**: tune_unit can skip calibrate_bench if starting_stock contains calibrated_fixture
- **W04/R09**: calibrate_bench is required if calibrated_fixture not in starting_stock
- **W04/R10**: shape_joint is required for activate_joint and assemble_unit
- **W04/R14**: assemble_unit fails without shape_joint
- **W04/R16**: package_unit fails without assemble_unit

## Conflicts Resolved
- **Cluster 100**: package_unit requires assemble_unit (confirmed by W04/R16), assemble_unit requires shape_joint (confirmed by W04/R14), activate_joint requires shape_joint (confirmed by W04/R12)
- **Cluster 1**: product-solis does not require assemble_unit (confirmed by W04/R04), product-luma requires assemble_unit (confirmed by W04/R05)
- **Cluster 3**: calibrate_bench is required if calibrated_fixture not in starting_stock (confirmed by W04/R09 and W04/R08)
