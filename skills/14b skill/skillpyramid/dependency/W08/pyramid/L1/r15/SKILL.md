---
name: dependency-w08-r15
description: |
  Delegated Calibration Prerequisite
---

# Delegated Calibration Prerequisite

## Purpose
Delegate calibration to the `calibrate-bench` skill to generate `output:calibrate_bench` as a prerequisite for subsequent operations.

## When to Use
When the workpiece requires a calibrated fixture as a prerequisite for core formation, tuning, or when the target is to produce `output:calibrate_bench`.

## Inputs / Expected Context
- No prior processing steps required (prerequisites managed by `calibrate-bench`).
- Workpiece must have sufficient work units to execute `calibrate-bench`.

## Workflow
1. [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]
2. Confirm `output:calibrate_bench` is available via inspection.

## Verification
- The `inspect` tool confirms `output:calibrate_bench` is available in `available_outputs`.
- No errors or missing prerequisites are reported during calibration.

## Constraints / Guardrails
- This skill assumes `calibrate-bench` has already been executed successfully.
- Repeating this skill after `calibrate-bench` completion will scrap the workpiece.

## Output
- `output:calibrate_bench` (the calibrated fixture output, delegated to `calibrate-bench`).
