---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Starting Stock
- Initial available outputs include any listed in `starting_stock`.

### Mandatory Processing Steps
- **activate_joint** requires `output:treat_core` and `output:form_core` (W04/R03). If missing, attempt fails (W04/R12).
- **shape_joint** is mandatory for all submissions (W04/R04, W04/R08–R10). No prerequisites if `output:form_core` is present (W04/R04).
- **assemble_unit** requires `output:shape_joint` (W04/R14). Fails without it (W04/R16).
- **tune_unit** requires `output:calibrate_bench` (W04/R07). Fails without it (W04/R17).
- **package_unit** requires `output:assemble_unit` and `output:tune_unit` (W04/R16–R17). Fails without both (W04/R20).

### Optional Steps
- **calibrate_bench** is optional for deliver submissions if `output:calibrate_bench` is in starting_stock (W04/R08–R10).
- **form_core** requires `output:treat_core` (W04/R02). Fails without it (W04/R11).

### Acceptance Rules
- **deliver** requires all outputs: `output:activate_joint`, `output:shape_joint`, `output:assemble_unit`, `output:tune_unit`, and `output:package_unit`. Steps must be executed even if outputs are in starting_stock (W04/R08–R10).
- **finish_work_order** accepts targets like `output:treat_core` (W04/R01) or `output:form_core` (W04/R02) if prerequisites are met.

### Rejected Operations
- **form_core** fails without `output:treat_core` (W04/R11).
- **activate_joint** fails without `output:treat_core` or `output:form_core` (W04/R12).
- **assemble_unit** fails without `output:shape_joint` (W04/R14).
- **package_unit** fails without `output:assemble_unit` or `output:tune_unit` (W04/R16–R17).

### Terminal Acceptance
- **deliver** succeeds only if all required outputs are generated (W04/R09–R10). Fails otherwise (W04/R20).
- **finish_work_order** succeeds if the target output is generated (W04/R01–R03).