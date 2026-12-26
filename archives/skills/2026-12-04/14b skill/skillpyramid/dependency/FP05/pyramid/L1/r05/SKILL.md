---
name: dependency-fp05-r05
description: |
  Generate door positions from wall network data
---

# Door Position Resolution

## Purpose
Locate scheduled openings in model coordinates using a pre-prepared wall network

## When to Use
After wall network preparation is complete but before final publication

## Inputs / Expected Context
- `assembled_plan` (from `stitch_sheets`)
- `east_metric` and `west_metric` (from calibration)
- `wall_network` (from wall-network-preparation)

## Workflow
1. [reuse skill: wall-network-preparation | when: wall network needed | provides: wall_network]
2. Execute `resolve_door_positions` using `split_axes` generated during the shared preparation workflow
3. Confirm `door_positions` is available in outputs

## Verification
Check that `door_positions` is present in available_outputs before publication

## Constraints / Guardrails
- Must follow wall-network-preparation in execution order
- Requires valid `split_axes` from shared preparation workflow
- Cannot be executed without prior wall network data

## Output
`door_positions` (coordinates of scheduled openings in model space)
