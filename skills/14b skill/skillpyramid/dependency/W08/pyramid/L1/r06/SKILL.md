---
name: dependency-w08-r06
description: |
  Delegated Calibration Workflow for Fixture Output
---

# Delegated Calibration Workflow for Fixture Output

## Purpose
Execute the foundational calibration step required for producing `output:calibrate_bench` by reusing the `calibrate-bench` skill.

## When to Use
When the workpiece requires `output:calibrate_bench` as a prerequisite for subsequent operations or as the final target output.

## Inputs / Expected Context
- No prior processing steps required (delegates entirely to `calibrate-bench`).
- Workpiece must have sufficient work units to complete calibration.

## Workflow
[reuse skill: calibrate-bench | when: workpiece requires calibrated fixture output | provides: output:calibrate_bench]

## Verification
- Use the `inspect` tool to confirm `output:calibrate_bench` is available in `available_outputs`.
- Ensure no errors are reported during calibration execution.

## Constraints / Guardrails
- Repeating `calibrate-bench` after completion will permanently scrap the workpiece.
- This skill only provides the calibration step; dependent operations must be handled separately.

## Output
- `output:calibrate_bench` (the calibrated fixture output).
