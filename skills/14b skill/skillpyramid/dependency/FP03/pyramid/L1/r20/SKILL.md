---
name: dependency-fp03-r20
description: |
  Room Floor Slab Delivery Workflow with Delegated Core Processing
---

# Room Floor Slab Delivery Workflow

## Purpose
Deliver floor slabs for enclosed rooms by reusing a pre-validated core processing workflow that handles calibration, stitching, and room boundary derivation.

## When to Use
When target is to deliver floor slabs and `assembled_plan`, `split_axes`, `wall_axes`, and `source_sheets` are available in starting_stock, with west_metric/east_metric calibration data already present.

## Inputs / Expected Context
- Pre-calibrated east/west drawing fragments (source_sheets)
- Starting_stock containing west_metric/east_metric calibration data
- Available_outputs including assembled_plan, wall_axes, split_axes

## Workflow
[reuse skill: calibrate-stitch-process-axes-trace-build | when: core processing required | provides: floor_slabs and room_boundaries]
Verify inventory contains floor_slabs and room_boundaries before submission

## Verification
Confirm presence of floor_slabs in inventory after reuse completion

## Constraints / Guardrails
- Assumes starting_stock already contains wall_network and room_boundaries prerequisites
- Cannot be used if wall_solids or door_positions are required in the workflow
- Only applicable when calibration data (west_metric/east_metric) is already available

## Output
- floor_slabs (room floor geometry)
- room_boundaries (enclosed space definitions)
