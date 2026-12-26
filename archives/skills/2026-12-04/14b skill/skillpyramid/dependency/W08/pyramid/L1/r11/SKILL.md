---
name: dependency-w08-r11
description: |
  Calibration Prerequisite for Core Formation with Reuse
---

# Calibration Prerequisite for Core Formation

## Purpose
Ensure the `calibrate_bench` operation is completed as a prerequisite for `form_core`, delegating to the shared calibration skill.

## When to Use
When preparing to run `form_core` and needing to ensure the `output:calibrate_bench` is available.

## Inputs / Expected Context
- Workpiece must have sufficient work units to complete calibration and core formation.
- No prior processing steps required (calibration is independent).

## Workflow
1. [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]
2. Run the `form_core` tool after calibration is confirmed via inspection.

## Verification
- The `inspect` tool confirms `output:calibrate_bench` is available in `available_outputs`.
- `form_core` executes without "missing_processing_prerequisite" errors.

## Constraints / Guardrails
- Do not repeat `calibrate_bench` after completion (scraps workpiece).
- Ensure `calibrate_bench` completes before any dependent operations.

## Output
- `output:form_core` (core formation output, contingent on successful calibration).
