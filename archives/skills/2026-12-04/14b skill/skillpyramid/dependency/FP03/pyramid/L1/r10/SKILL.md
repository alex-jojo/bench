---
name: dependency-fp03-r10
description: |
  Room Floor Slab Preparation Workflow with Door Position Constraints
---

# Room Floor Slab Preparation Workflow with Door Position Constraints

## Purpose
Provide conditional floor slab generation workflow that avoids invalid door positioning dependencies while retaining room boundary derivation

## When to Use
When starting with calibrated fragments and needing floor_slabs, but requiring explicit control over door position resolution dependencies

## Inputs / Expected Context
- Calibrated east/west fragments (east_metric/west_metric)
- Assembled_plan from stitch_sheets
- Available_outputs including wall_network and room_boundaries
- Explicit requirement to avoid premature door positioning

## Workflow
[reuse skill: calibrate-stitch-process-axes-trace-build | when: generating floor_slabs from fragments | provides: floor_slabs and room_boundaries]
- Verify wall_solids are not required before resolving door positions
- Skip resolve_door_positions unless wall_solids are explicitly needed

## Verification
Confirm floor_slabs in inventory and absence of voided operations from premature door positioning attempts

## Constraints / Guardrails
- Explicitly avoids resolve_door_positions unless wall_solids are confirmed
- Cannot be used with workflows requiring metric_mosaic calibration
- Depends on calibrate-stitch-process-axes-trace-build for core geometry generation
- Maintains R10's finding about invalid door positioning without wall solids

## Output
- floor_slabs (room floor geometry)
- room_boundaries (enclosed space definitions)
