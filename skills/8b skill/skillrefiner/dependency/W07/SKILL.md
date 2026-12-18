---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- **Starting stock**: `treat_core`, `activate_joint`, `form_core`, `shape_joint` (available in starting_stock)
- **Prerequisites**:
  - `form_core` requires `treat_core` (from starting_stock or produced by `treat_core` tool)
  - `assemble_unit` requires `treat_core`, `form_core`, `activate_joint`, and `shape_joint` in sequence
  - `calibrate_bench` requires `assemble_unit` as prerequisite
  - `package_unit` requires `calibrate_bench` and `tune_unit`
  - `deliver` requires `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit`

## Processing sequence
1. **Check starting_stock**: If `treat_core` is missing, run `treat_core` tool to produce `output:treat_core`
2. Run `form_core` to produce `output:form_core` (requires `treat_core`)
3. If `activate_joint` is missing, run `activate_joint` to produce `output:activate_joint`
4. Run `shape_joint` (requires `activate_joint`)
5. Run `assemble_unit` (requires `treat_core`, `form_core`, `activate_joint`, `shape_joint` in sequence)
6. Run `calibrate_bench` (requires `assemble_unit`)
7. Run `tune_unit` (no explicit prerequisites, but required for `package_unit`)
8. Run `package_unit` (requires `calibrate_bench` and `tune_unit`)
9. Run `deliver` (requires all outputs from steps 2-8)

## Exceptions
- If `activate_joint` is already in starting_stock, skip step 3
- If `shape_joint` can be run directly with `activate_joint` from starting_stock, skip step 4
- If `tune_unit` is not required for delivery, omit step 7 (but `package_unit` still needs it)

## Terminal acceptance
- Use `deliver` tool when all required outputs (`form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are available
- Use `finish_work_order` for local targets if fewer steps are needed

## Key observations
- `form_core` requires `treat_core` (W07/R02) but failed in W07/R11 due to missing additional inputs (confirmed by Cluster 101)
- `assemble_unit` must follow `treat_core`, `form_core`, `activate_joint`, and `shape_joint` in sequence (W07/R05, W07/R10)
- `package_unit` requires both `calibrate_bench` and `tune_unit` (W07/R17, W07/R18)
- `deliver` fails if `package_unit` or `tune_unit` are missing (W07/R19, W07/R20)

