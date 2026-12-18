---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Prerequisites
- **form_core** requires `output:treat_core` (W12/R02, W12/R11)
- **shape_joint** requires `output:activate_joint` (W12/R04, W12/R12)
- **assemble_unit** requires `output:form_core` (W12/R05, W12/R07)
- **calibrate_bench** requires `output:shape_joint` (W12/R09, W12/R10)
- **package_unit** requires `output:assemble_unit` (W12/R16, W12/R17)
- **deliver** requires `output:package_unit` (W12/R20)
- **product-orion** requires `output:assemble_unit` and `output:package_unit` (W12/R18, W12/R19)

### Execution order
- `shape_joint` must precede `calibrate_bench` (W12/R09, W12/R10)
- `treat_core` must precede `form_core` (W12/R11, W12/R14)
- `form_core` must precede `assemble_unit` (W12/R05, W12/R07)
- `assemble_unit` must precede `package_unit` (W12/R16, W12/R17)

### Acceptance
- **product-orion** requires `output:assemble_unit` and `output:package_unit` (W12/R18, W12/R19)
- **deliver** requires `output:package_unit` (W12/R20)

## Exceptions
- `activate_joint` and `calibrate_bench` are standalone (W12/R03, W12/R06)
- `treat_core` is standalone but required for `form_core` (W12/R01, W12/R11)

## Terminal acceptance
- Use `deliver` when `output:package_unit` is available
- Use `finish_work_order` for local targets with all required outputs

