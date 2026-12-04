---
name: calibrate-bench
description: |
  Run the fixture calibration to produce its calibrated fixture output.
---

# Calibrate Bench

## Purpose
Execute the calibration station to generate the `output:calibrate_bench` output, which serves as a foundational prerequisite for core formation, tuning, and other dependent operations across production sequences.

## When to Use
When the workpiece requires a calibrated fixture as a prerequisite for subsequent processing steps (e.g., `form_core`, `tune_unit`, `assemble_unit`) or when the target is to directly produce `output:calibrate_bench`.

## Inputs / Expected Context
- No prior processing steps required (can be executed independently).
- Workpiece must have sufficient work units to complete the calibration operation.

## Workflow
1. [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]
2. Confirm the output `output:calibrate_bench` is generated via inspection.

## Verification
- The `inspect` tool confirms `output:calibrate_bench` is available in `available_outputs`.
- No errors or missing prerequisites are reported during calibration.

## Constraints / Guardrails
- Repeating `calibrate-bench` after completion will scrap the workpiece.
- Calibration must be completed before any dependent operations (e.g., `form_core`, `tune_unit`, `assemble_unit`).

## Output
- `output:calibrate_bench` (the calibrated fixture output).
