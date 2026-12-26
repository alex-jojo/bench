---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Starting Stock
- Initial available outputs determine skipped processing:
  - If `output:activate_joint` is present, `shape_joint` may bypass `form_core`/`treat_core` (W06/R06).
  - If `output:form_core` is absent, `form_core` must be executed before `assemble_unit` (W06/R02, W06/R09).
  - If `output:treat_core` is absent, `treat_core` must be executed before `form_core`/`shape_joint` (W06/R10).

## Successful Operations
### Prerequisites
- `assemble_unit` requires: [output:treat_core, output:form_core, output:shape_joint, output:activate_joint] (W06/R05, W06/R13).
- `shape_joint` requires: `output:activate_joint` in starting_stock or completed_operations (W06/R04, W06/R12).
- `calibrate_bench` requires: prior completion of `shape_joint` or `assemble_unit` (W06/R15, W06/R10).
- `deliver` requires: `output:package_unit` (W06/R20).
- `finish_work_order` accepts: `output:activate_joint` or `output:shape_joint` as valid targets (W06/R03, W06/R04).

### Execution Order
1. `treat_core` (if needed) → `form_core` (if needed) → `activate_joint` (if needed) → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` (if needed) → `package_unit` (if needed) → `deliver`/`finish_work_order`.

## Rejected Operations
- `assemble_unit` fails if missing: [output:treat_core, output:form_core, output:shape_joint, output:activate_joint] (W06/R13, W06/R14).
- `calibrate_bench` fails without prior `shape_joint` or `assemble_unit` (W06/R15).
- `tune_unit` fails without `package_unit` or other unobserved prerequisites (W06/R16, W06/R17).
- `package_unit` fails without `assemble_unit` or `tune_unit` (W06/R18).
- `finish_work_order` rejects incomplete outputs for `product-vela` (W06/R19).

## Terminal Acceptance
- `deliver` requires all outputs in its acceptance rule, including `output:package_unit` (W06/R20).
- `finish_work_order` accepts `output:activate_joint` or `output:shape_joint` if they meet target rules (W06/R03, W06/R04).
- `calibrate_bench` must precede `assemble_unit` (W06/R10).
- `shape_joint` and `calibrate_bench` must be completed before terminal submission (W06/R06, W06/R08).