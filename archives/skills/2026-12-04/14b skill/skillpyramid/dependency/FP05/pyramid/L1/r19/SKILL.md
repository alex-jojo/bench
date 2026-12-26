---
name: dependency-fp05-r19
description: |
  Assemble Wall Network and Calibrate Mosaic for Complete Model
---

# Assemble Wall Network and Calibrate Mosaic

## Purpose
Generate a connected wall network and calibrate the assembled plan to produce a complete model with metric alignment.

## When to Use
When the goal is to deliver a `complete_model` requiring both geometric wall connectivity and calibrated plan metrics.

## Inputs / Expected Context
- `assembled_plan` (from `stitch_sheets`)
- `east_metric` and `west_metric` (from calibration steps)
- Tools: [reuse skill: wall-network-preparation | when: assembled_plan available | provides: connected wall geometry], `calibrate_mosaic`

## Workflow
1. [reuse skill: wall-network-preparation | when: assembled_plan available | provides: connected wall geometry]
2. Calibrate the `assembled_plan` using `calibrate_mosaic` to generate `metric_mosaic`

## Verification
Confirm presence of both `wall_network` (from wall-network-preparation) and `metric_mosaic` (from calibrate_mosaic) in available_outputs

## Constraints / Guardrails
- Requires valid `assembled_plan` with aligned fragments before execution
- `wall-network-preparation` must complete successfully before calibration
- Cannot be rerun after completion (single-use processing)

## Output
`metric_mosaic` (calibrated plan with metric alignment) and `wall_network` (connected wall geometry)
