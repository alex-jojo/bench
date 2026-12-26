---
name: dependency-w12-r09
description: |
  Product Assembly and Delivery Workflow with Reused Core Operations
---

# Product Assembly and Delivery Workflow

## Purpose
Assemble and deliver a product by reusing core treatment, joint activation, and prerequisite validation operations as foundational steps.

## When to Use
When executing a product assembly and delivery workflow that requires core treatment, joint activation, and validation of processing prerequisites.

## Inputs / Expected Context
- Unprocessed workpiece with no prior outputs
- No conflicting resources or incomplete operations

## Workflow
1. [reuse skill: core-treatment-activation-validation | when: core/joint preparation | provides: treated core and activated joint]
2. Execute `form_core` to produce `output:form_core` (core formation)
3. Execute `assemble_unit` to combine components
4. Execute `shape_joint` to prepare joint
5. Execute `calibrate_bench` to ensure fixture readiness
6. Execute `tune_unit` to finalize unit calibration
7. Execute `package_unit` to package the product
8. Submit via `deliver` for acceptance

## Verification
- Confirm availability of `output:treat_core` and `output:activate_joint` from reused skill
- Validate `output:form_core` is generated post-core treatment
- Ensure all intermediate outputs (assemble_unit, shape_joint, calibrate_bench, tune_unit, package_unit) are completed before delivery

## Constraints / Guardrails
- Processing is single-use; repeating operations after completion scraps the workpiece
- Prerequisite validation must occur before dependent operations (e.g., `form_core` requires `treat_core`, `shape_joint` requires `activate_joint`)
- Delivery acceptance depends on completing all product-specific processing steps

## Output
- `output:deliver` (accepted product delivery)
