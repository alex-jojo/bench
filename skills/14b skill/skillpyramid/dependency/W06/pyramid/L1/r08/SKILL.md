---
name: dependency-w06-r08
description: |
  Product Delivery Workflow with Form Core Reuse
---

# Product Delivery Workflow with Form Core Reuse

## Purpose
Deliver a qualified product by executing a sequence of operations that includes reusing the `form-core-output` skill when required.

## When to Use
When delivering a product that requires `output:form_core`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, and `output:package_unit`, and the starting stock may lack `output:form_core`.

## Inputs / Expected Context
- Starting stock with `output:activate_joint`, `output:treat_core` (optional)
- Missing `output:form_core` (triggers reuse of `form-core-output`)
- Sufficient work units (6 units total for all steps)

## Workflow
1. [reuse skill: form-core-output | when: missing form_core | provides: form_core]
2. Execute **Shape joint** (output:shape_joint)
3. Execute **Assemble unit** (output:assemble_unit)
4. Execute **Calibrate bench** (output:calibrate_bench)
5. Execute **Tune unit** (output:tune_unit)
6. Execute **Package unit** (output:package_unit)
7. Submit via **Deliver** (submission tool)

## Verification
- Confirm `output:form_core` is present via inspection after step 1.
- Ensure all six processing steps complete successfully and submission is valid.

## Constraints / Guardrails
- Single-use processing: Repeating any step scrapps the workpiece.
- Resource cost: 6 work units consumed (one per step).
- Submission tool `deliver` is valid only when all required outputs are present.

## Output
Valid delivery submission with all required outputs completed.
