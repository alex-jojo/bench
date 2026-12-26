---
name: dependency-w12-r05
description: |
  Product-Orion Assembly Sequence with Reused Core Treatment and Joint Activation
---

# Product-Orion Assembly Sequence with Reused Core Treatment and Joint Activation

## Purpose
Assemble a qualified `product-orion` by reusing foundational core treatment and joint activation operations, then executing dependent assembly and calibration steps.

## When to Use
When assembling a `product-orion` after validating core treatment and joint activation prerequisites through the shared `core-treatment-activation-validation` skill.

## Inputs / Expected Context
- Unprocessed workpiece with no prior outputs
- No conflicting resources or incomplete operations

## Workflow
1. [reuse skill: core-treatment-activation-validation | when: prerequisite validation | provides: treat_core and activate_joint]
2. Execute `form_core` (core-forming station) using validated `output:treat_core`
3. Execute `assemble_unit` (assembly station)
4. Execute `shape_joint` (joint-shaping station) using validated `output:activate_joint`
5. Execute `calibrate_bench` (fixture calibration)
6. Execute `tune_unit` (tuning station)

## Verification
- Confirm availability of all required outputs: `form_core`, `assemble_unit`, `shape_joint`, `calibrate_bench`, `tune_unit`
- Ensure `output:treat_core` and `output:activate_joint` are available from reused skill
- Validate no processing errors or workpiece scrapping during execution

## Constraints / Guardrails
- Processing is single-use; repeating operations after completion scraps the workpiece
- Prerequisite validation must occur before dependent operations (e.g., `form_core` requires `treat_core`, `shape_joint` requires `activate_joint`)
- Starting stock must be unprocessed; outputs are generated through the reused skill

## Output
- Qualified `product-orion` with all required outputs available for submission via `finish_work_order`
