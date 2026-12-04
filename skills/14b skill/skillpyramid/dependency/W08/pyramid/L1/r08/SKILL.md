---
name: dependency-w08-r08
description: |
  Product Assembly and Delivery Workflow with Reused Calibration
---

# Product Assembly and Delivery Workflow with Reused Calibration

## Purpose
Execute a product assembly and delivery sequence that delegates foundational calibration to the `calibrate-bench` skill, ensuring prerequisite fulfillment for core formation, tuning, and packaging operations.

## When to Use
When assembling and delivering a product that requires:
- Core formation (`form_core`)
- Unit assembly (`assemble_unit`)
- Unit tuning (`tune_unit`)
- Packaging (`package_unit`)
- Calibration as a prerequisite for these operations

## Inputs / Expected Context
- Starting stock must include `treat_core`, `activate_joint`, and `shape_joint`
- Workpiece must have sufficient work units to complete all required processing steps

## Workflow
1. [reuse skill: calibrate-bench | when: prerequisite for core formation/tuning | provides: output:calibrate_bench]
2. Run `form_core` to produce `output:form_core`
3. Run `assemble_unit` to produce `output:assemble_unit`
4. Run `tune_unit` to produce `output:tune_unit`
5. Run `package_unit` to produce `output:package_unit`
6. Submit via `deliver` after inspection confirms all outputs

## Verification
- `inspect` confirms availability of:
  - `output:calibrate_bench` (from reused skill)
  - `output:form_core`
  - `output:assemble_unit`
  - `output:tune_unit`
  - `output:package_unit`
- All processing steps appear in `episode_completed_operations` in correct order

## Constraints / Guardrails
- Calibration must be completed before `form_core`, `tune_unit`, or `assemble_unit`
- Repeating any processing step after completion will scrap the workpiece
- Work units must be sufficient for all required operations

## Output
- Delivered product with all required outputs completed in sequence
