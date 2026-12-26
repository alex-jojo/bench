---
name: dependency-w12-r20
description: |
  Packaging Required for Delivery with Prerequisite Validation
---

# Packaging Required for Delivery with Prerequisite Validation

## Purpose
Ensure delivery compliance by completing `package_unit` after validating prerequisites through reuse of core treatment and joint activation workflows.

## When to Use
When preparing for delivery, after completing core treatment, joint activation, and all dependent operations (e.g., `form_core`, `assemble_unit`).

## Inputs / Expected Context
- Workpiece with outputs from [reuse skill: core-treatment-activation-validation | when: core/joint prerequisites | provides: treat_core/activate_joint]
- Completed `assemble_unit` output
- No conflicting resources or incomplete operations

## Workflow
1. [reuse skill: core-treatment-activation-validation | when: core/joint prerequisites | provides: treat_core/activate_joint]
2. Execute `package_unit` to produce `output:package_unit`

## Verification
- Confirm availability of `output:package_unit`
- Ensure prerequisite validation via core-treatment-activation-validation is completed (treat_core and activate_joint outputs are present)

## Constraints / Guardrails
- `package_unit` must be completed before delivery
- Prerequisite validation (via core-treatment-activation-validation) must be completed before `package_unit`
- Delivery requires all outputs in the product’s acceptance rule (including `package_unit`)

## Output
- `output:package_unit` (packaging completed)
