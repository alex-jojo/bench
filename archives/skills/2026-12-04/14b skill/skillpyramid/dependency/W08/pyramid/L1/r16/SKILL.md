---
name: dependency-w08-r16
description: |
  Calibration prerequisite for tuning with reuse reference
---

# Calibration Prerequisite for Tuning

## Purpose
Ensure the calibrated fixture output (`output:calibrate_bench`) is available as a prerequisite before executing `tune_unit`

## When to Use
When preparing to execute `tune_unit` and needing to verify the calibration dependency is satisfied

## Inputs / Expected Context
- Workpiece must have sufficient work units
- `output:calibrate_bench` must be available in available_outputs

## Workflow
1. [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]
2. Execute `tune_unit` after confirming `output:calibrate_bench` is available

## Verification
- `inspect` confirms `output:calibrate_bench` exists in available_outputs
- No errors reported during `tune_unit` execution if prerequisite is satisfied

## Constraints / Guardrails
- Repeating `calibrate_bench` after completion will scrap the workpiece
- Calibration must be completed before `tune_unit` is invoked

## Output
- `output:tune_unit` (if calibration prerequisite is satisfied)
