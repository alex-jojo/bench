---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### Starting Stock & Core Processing
- If starting_stock contains `treat_core`, process `form_core` before submission (evidenced by W09/R02).
- If starting_stock lacks `form_core` or `shape_joint`, process `form_core` and `shape_joint` before `assemble_unit` (W09/R09, W09/R10).
- `form_core` requires `treat_core` as a prerequisite (W09/R11).
- `assemble_unit` requires `form_core` (W09/R13).

### Target Acceptance Rules
#### Product-luma
- Requires `[form_core, treat_core, assemble_unit]` or `[form_core, treat_core, package_unit]` (W09/R05, W09/R18).
- If `assemble_unit` is used, it must complete before `package_unit` (W09/R09).

#### Product-vela
- Requires `[form_core, activate_joint, tune_unit]` or `[form_core, activate_joint, package_unit]` (W09/R06, W09/R19).
- `activate_joint` can be in starting_stock (W09/R03, W09/R04).

#### Delivery
- Requires `calibrate_bench`, `tune_unit`, and `package_unit` (W09/R08, W09/R20).
- `tune_unit` requires `package_unit` (W09/R15).
- If `form_core` or `shape_joint` are not in starting_stock, `assemble_unit` is mandatory (W09/R09, W09/R10).

### Processing Dependencies
- `shape_joint` requires `activate_joint` (W09/R04).
- `tune_unit` requires `assemble_unit` (W09/R16).
- `calibrate_bench` can execute without `assemble_unit` or `package_unit` (W09/R14).

### Terminal Acceptance
- Use `deliver` only when all delivery acceptance outputs are available.
- Use `finish_work_order` for local targets like `activate_joint` or `shape_joint` (W09/R03, W09/R04).

## Key Observations
- `shape_joint` failure in W09/R12 suggests missing `activate_joint` (unconfirmed dependency).
- `tune_unit` failure in W09/R16 confirms `assemble_unit` is required.
- W09/R17 rules out `package_unit` completion without `tune_unit`.
- W09/R18 and W09/R19 confirm `assemble_unit` and `package_unit` are critical for final acceptance.

Confidence:0.8