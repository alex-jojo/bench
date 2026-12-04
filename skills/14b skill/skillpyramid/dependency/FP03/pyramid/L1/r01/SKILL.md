---
name: dependency-fp03-r01
description: |
  Assemble Floor Slabs via Reused Calibration-Processing Workflow
---

# Assemble Floor Slabs via Reused Calibration-Processing Workflow

## Purpose
Delegate floor slab assembly to the standardized `calibrate-stitch-process-axes-trace-build` workflow, which handles calibration, stitching, axis processing, and room tracing as prerequisites.

## When to Use
When generating `floor_slabs` from uncalibrated drawing fragments and requiring `room_boundaries` as prerequisites, but without needing additional steps like door positioning or wall extrusion.

## Inputs / Expected Context
- Uncalibrated east/west drawing fragments (source_sheets)
- Starting_stock containing west_metric/east_metric calibration data
- Requirement for floor_slabs and room_boundaries as core outputs

## Workflow
1. [reuse skill: calibrate-stitch-process-axes-trace-build | when: generating floor_slabs from uncalibrated fragments | provides: floor_slabs and room_boundaries]

## Verification
Confirm presence of both floor_slabs and room_boundaries in inventory after execution

## Constraints / Guardrails
- This capability is strictly narrower than skills requiring additional steps like door position resolution or wall extrusion
- Cannot be used if wall_solids or door_positions are already required in the workflow
- Reuse only when starting_stock lacks pre-processed wall_network or room_boundaries

## Output
- floor_slabs (room floor geometry)
- room_boundaries (enclosed space definitions)
