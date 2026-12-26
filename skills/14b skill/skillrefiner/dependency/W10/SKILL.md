---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Starting Stock Requirements
- **output:treat_core**: Available in starting_stock for delivery/product-luma/vela (W10/R01, W10/R05, W10/R10)
- **output:activate_joint**: Required for shape_joint (W10/R12) and optional for local targets (W10/R03)
- **output:form_core**: Required for assemble_unit even if treat_core is present (W10/R05, W10/R09)
- **output:shape_joint**: Required for assemble_unit (W10/R09) and product-luma (W10/R18)

## Successful Operations
### Local Targets
- **finish_work_order**: Accepts:
  - output:activate_joint (W10/R03)
  - output:shape_joint (W10/R04)
  - output:treat_core (W10/R01)

### Product-luma
- Required sequence: form_core → assemble_unit (W10/R05, W10/R09)
- Must include: output:form_core, output:assemble_unit, and at least one additional output (W10/R18)

### Delivery
- Required sequence: form_core → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver (W10/R10)
- Starting_stock must include: output:treat_core, output:shape_joint, output:activate_joint (W10/R10)
- All outputs must be present: output:calibrate_bench, output:tune_unit, output:package_unit (W10/R20)

## Rejected Operations
- **shape_joint**: Fails without output:activate_joint (W10/R12, W10/R13)
- **assemble_unit**: Fails without output:form_core, output:shape_joint, or output:activate_joint (W10/R13, W10/R14)
- **calibrate_bench**: Fails without output:shape_joint (W10/R14, W10/R15)
- **tune_unit**: Fails without untested prerequisites (W10/R16)
- **package_unit**: Fails without output:tune_unit (W10/R17)
- **deliver**: Fails without output:package_unit (W10/R20)

## Terminal Acceptance
- **deliver**: Requires output:package_unit (W10/R20)
- **finish_work_order**: Accepts output:treat_core (W10/R01), output:form_core (W10/R02), output:activate_joint (W10/R03), output:shape_joint (W10/R04)
- **product-vela**: Requires 5 outputs (W10/R19): output:form_core, output:treat_core, output:activate_joint, output:assemble_unit, output:shape_joint (4 completed in W10/R19)

## Key Observations
- **Cluster 0**: form_core must be executed explicitly for assemble_unit (W10/R05, W10/R09)
- **Cluster 1**: shape_joint requires activate_joint (W10/R12, W10/R13)
- **Cluster 2**: calibrate_bench may precede/precede assemble_unit but must precede tune_unit (W10/R07/R08)
- **Cluster 102**: product-luma requires ≥3 outputs (W10/R18), product-vela requires ≥5 (W10/R19)
- **Cluster 101**: package_unit requires tune_unit (W10/R17), deliver requires package_unit (W10/R20)
- **Unresolved**: tune_unit prerequisites (W10/R16) and product-vela's missing output (W10/R19)
