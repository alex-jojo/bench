---
name: dependency-fp03-r06
description: |
  Generate door positions by reusing the shared calibration-stitching workflow
---

# Resolve-Door-Positions Workflow

## Purpose
Generate `door_positions` by reusing the shared `calibrate-stitch-process-axes-trace-build` workflow and applying door position resolution logic

## When to Use
When door_positions are required as output and the shared calibration-stitching workflow has already been executed

## Inputs / Expected Context
- Uncalibrated east/west drawing fragments (source_sheets)
- Starting_stock containing west_metric/east_metric calibration data

## Workflow
1. [reuse skill: calibrate-stitch-process-axes-trace-build | when: calibration-stitching required | provides: assembled_plan, wall_network, room_boundaries]
2. Resolve door positions in model coordinates (resolve_door_positions)

## Verification
Confirm presence of `door_positions` in inventory after execution

## Constraints / Guardrails
- Requires prior execution of calibrate-stitch-process-axes-trace-build workflow
- Cannot be used independently of the shared calibration-stitching workflow
- Only applicable when door_positions are explicitly required in the deliverable

## Output
- door_positions (model coordinates of scheduled openings)
