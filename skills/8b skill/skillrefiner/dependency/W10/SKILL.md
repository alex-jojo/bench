---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Product-vela**: Requires `shape_joint`, `assemble_unit`, and `calibrate_bench` (confirmed by W10/R06). `assemble_unit` requires `form_core` (W10/R09), and `calibrate_bench` must precede `tune_unit` (W10/R08).
- **Product-luma**: Requires `form_core`, `treat_core`, and `assemble_unit` (W10/R05). `assemble_unit` requires `form_core` (W10/R09), but additional steps may be needed (W10/R18).
- **Delivery**: Requires `package_unit` (W10/R20). `package_unit` must precede `deliver` (W10/R09).
- **Shape_joint**: Requires `input:activated_joint` from starting_stock (W10/R04).
- **Assemble_unit**: Requires `output:form_core` (W10/R09, W10/R13).
- **Tune_unit**: Requires `output:calibrate_bench` (W10/R13, W10/R16).
- **Deliver**: Requires `output:package_unit` (W10/R20).

## Exceptions
- `treat_core` can be submitted directly if in starting_stock (W10/R01), but `form_core` is required for some targets (W10/R02).
- `calibrate_bench` prerequisites remain unresolved (Cluster 101).

## Terminal acceptance
- Use `finish_work_order` for local targets (e.g., `treat_core` in W10/R01).
- Use `deliver` for delivery targets only after `package_unit` (W10/R20).

## Unresolved
- `calibrate_bench` prerequisites (Cluster 101).
