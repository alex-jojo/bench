---
name: dependency-w08-r18
description: |
  Provisional Skill: Assemble Product-Nova Components with Required Packaging
---

# Assemble Product-Nova Components with Required Packaging

## Purpose
Produce `product-nova` by assembling validated components, ensuring all required outputs including fixture calibration are completed before submission.

## When to Use
When the workpiece requires assembling `product-nova` with confirmed prerequisites: `output:assemble_unit`, `output:form_core`, and `output:calibrate_bench`.

## Inputs / Expected Context
- [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]
- Workpiece must include `output:treat_core` and `output:shape_joint` (prerequisites for `assemble_unit`)
- Sufficient work units to complete `assemble_unit` and `form_core`

## Workflow
1. Ensure `output:treat_core` and `output:shape_joint` are completed via prior steps.
2. Run `form_core` to generate `output:form_core`.
3. Use [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench] to generate `output:calibrate_bench`.
4. Execute `assemble_unit` to produce `output:assemble_unit`.
5. Verify all required outputs (`assemble_unit`, `form_core`, `calibrate_bench`) are available.
6. Submit via `finish_work_order` only when all outputs are confirmed.

## Verification
- `inspect` confirms availability of `output:assemble_unit`, `output:form_core`, and `output:calibrate_bench`.
- No errors reported during calibration or assembly steps.

## Constraints / Guardrails
- Repeating `calibrate_bench` after completion scraps the workpiece.
- Submission fails if `output:package_unit` or `output:tune_unit` are required but untested (per original trajectory).

## Output
- `product-nova` (accepted via `finish_work_order` when all required outputs are confirmed)
