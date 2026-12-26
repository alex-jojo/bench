---
name: dependency-w12-r06
description: |
  Calibrated Fixture Production Workflow with Reused Core Operations
---

# Calibrated Fixture Production Workflow

## Purpose
Produce a calibrated fixture by reusing fundamental core treatment and joint activation operations, then executing shape and calibration steps.

## When to Use
When producing `output:calibrate_bench` as the final output, leveraging shared atomic operations for joint activation and prerequisite validation.

## Inputs / Expected Context
- Unprocessed workpiece with no prior outputs
- No conflicting resources or incomplete operations

## Workflow
1. [reuse skill: core-treatment-activation-validation | when: activate_joint required | provides: activate_joint and prerequisite validation]
2. Execute `shape_joint` to produce `output:shape_joint` (joint shaping)
3. Execute `calibrate_bench` to produce `output:calibrate_bench` (fixture calibration)

## Verification
- Confirm availability of `output:activate_joint` from reused skill
- Ensure `output:shape_joint` precedes `output:calibrate_bench`
- Validate no processing errors or workpiece scrapping during execution

## Constraints / Guardrails
- Reused operations must complete successfully before proceeding
- `calibrate_bench` requires `output:shape_joint` as prerequisite
- Processing is single-use; repeating operations scraps the workpiece

## Output
- `output:calibrate_bench` (calibrated fixture)
