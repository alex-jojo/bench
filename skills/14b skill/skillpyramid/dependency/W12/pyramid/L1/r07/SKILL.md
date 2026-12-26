---
name: dependency-w12-r07
description: |
  Product-Orion Assembly Sequence with Reused Core Treatment
---

# Product-Orion Assembly Sequence

## Purpose
Assemble Product-Orion using a sequence of unit tuning, core treatment, and assembly, leveraging reusable atomic operations for core treatment and validation.

## When to Use
When assembling Product-Orion with pre-validated core treatment and joint activation, ensuring optimal call efficiency and compliance with prerequisite dependencies.

## Inputs / Expected Context
- Unprocessed workpiece with no prior outputs
- Starting stock includes pre-validated `output:shape_joint` and `output:calibrate_bench`
- No conflicting resources or incomplete operations

## Workflow
1. Execute `tune_unit` to produce `output:tune_unit` (unit tuning)
2. [reuse skill: core-treatment-activation-validation | when: core treatment required | provides: treated core and prerequisite validation]
3. Execute `form_core` to produce `output:form_core` (core forming)
4. Execute `assemble_unit` to produce `output:assemble_unit` (unit assembly)
5. Submit via `finish_work_order` to complete Product-Orion target

## Verification
- Confirm availability of `output:treat_core` from reused skill
- Ensure `output:form_core` and `output:assemble_unit` are completed without workpiece scrapping
- Validate prerequisite dependencies through reused skill's verification

## Constraints / Guardrails
- Processing is single-use; repeating operations after completion scraps the workpiece
- Prerequisite validation must occur before dependent operations (e.g., `form_core` requires `treat_core`)
- Starting stock must include `output:shape_joint` and `output:calibrate_bench` for reuse

## Output
- `output:assemble_unit` (Product-Orion assembly)
- Verified completion of Product-Orion target via `finish_work_order`
