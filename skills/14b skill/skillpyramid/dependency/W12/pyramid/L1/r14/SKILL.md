---
name: dependency-w12-r14
description: |
  Calibrate Fixture Output with Prerequisite Validation
---

# Calibrate Fixture Output with Prerequisite Validation

## Purpose
Produce the `calibrate_bench` output by delegating foundational prerequisite validation (core treatment, joint activation) to the shared `core-treatment-activation-validation` skill.

## When to Use
When calibrating the fixture output (`calibrate_bench`) after ensuring core treatment and joint activation prerequisites are validated via the shared atomic skill.

## Inputs / Expected Context
- Unprocessed workpiece with no prior outputs
- No conflicting resources or incomplete operations

## Workflow
1. [reuse skill: core-treatment-activation-validation | when: core treatment and joint activation required | provides: validated prerequisites for downstream operations]
2. Execute `calibrate_bench` to produce `output:calibrate_bench` (fixture calibration)

## Verification
- Confirm availability of `output:calibrate_bench` post-processing
- Ensure no processing errors or workpiece scrapping during execution

## Constraints / Guardrails
- Processing is single-use; repeating operations after completion scraps the workpiece
- Prerequisite validation must occur before `calibrate_bench` (via core-treatment-activation-validation)

## Output
- `output:calibrate_bench` (fixture calibration)
