---
name: dependency-fp05-r01
description: |
  Provisional Skill: Door Position Resolution Workflow
---

# Door Position Resolution Workflow

## Purpose
Resolve door positions in model coordinates (`door_positions`) by leveraging a pre-prepared wall network.

## When to Use
When resolving door positions after wall network preparation is complete.

## Inputs / Expected Context
- `assembled_plan` (from `stitch_sheets`)
- `east_metric` and `west_metric` (from calibration steps)
- [reuse skill: wall-network-preparation | when: wall geometry assembly | provides: connected wall network]

## Workflow
1. Resolve door positions using the processed wall network with `resolve_door_positions`

## Verification
Confirm `door_positions` is present in available_outputs after execution

## Constraints / Guardrails
- Requires successful completion of `wall-network-preparation` before execution
- Cannot be rerun after completion (single-use processing)
- Depends on valid `assembled_plan` and calibrated fragments (`east_metric`, `west_metric`)

## Output
`door_positions` (model coordinates for scheduled openings)
