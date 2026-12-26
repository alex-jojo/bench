---
name: dependency-w12-r18
description: |
  Product-orion Assembly Workflow with Reused Core and Joint Operations
---

# Product-orion Assembly Workflow

## Purpose
Assemble product-orion by reusing core treatment, joint activation, and prerequisite validation as foundational steps, then executing calibration, tuning, and core formation.

## When to Use
When assembling product-orion, requiring core treatment, joint activation, calibration, tuning, and core formation as intermediate steps before delivery.

## Inputs / Expected Context
- Unprocessed workpiece with no prior outputs
- No conflicting resources or incomplete operations

## Workflow
1. [reuse skill: core-treatment-activation-validation | when: core and joint preparation | provides: core treatment and joint activation]
2. Execute `shape_joint` to produce `output:shape_joint` (joint shaping)
3. Run `calibrate_bench` to produce `output:calibrate_bench` (fixture calibration)
4. Execute `tune_unit` to produce `output:tune_unit` (unit tuning)
5. Run `form_core` to produce `output:form_core` (core forming)
6. Verify all required outputs (`output:treat_core`, `output:activate_joint`, `output:shape_joint`, `output:calibrate_bench`, `output:tune_unit`, `output:form_core`) are available
7. Submit via `finish_work_order` after ensuring all product-orion acceptance rules are satisfied

## Verification
- Confirm availability of `output:treat_core` and `output:activate_joint` from reused skill
- Ensure `output:shape_joint` is generated after joint activation
- Verify `output:calibrate_bench`, `output:tune_unit`, and `output:form_core` are completed
- Confirm all required outputs are present before submission

## Constraints / Guardrails
- Processing is single-use; repeating operations after completion scraps the workpiece
- Prerequisite validation must occur before dependent operations (e.g., `form_core` requires `treat_core`, `shape_joint` requires `activate_joint`)
- Submission requires all product-orion acceptance rules to be satisfied, including untested possibilities like `output:assemble_unit` or `output:package_unit`

## Output
- `output:treat_core` (core treatment)
- `output:activate_joint` (joint activation)
- `output:shape_joint` (joint shaping)
- `output:calibrate_bench` (fixture calibration)
- `output:tune_unit` (unit tuning)
- `output:form_core` (core forming)
- Verified product-orion acceptance rules for submission
