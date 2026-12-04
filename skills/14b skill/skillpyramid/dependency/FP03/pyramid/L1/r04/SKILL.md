---
name: dependency-fp03-r04
description: |
  Extrude walls and cut openings after generating floor slabs via shared workflow
---

# Extrude Walls Before Cutting Openings (Revised)

## Purpose
Ensure `walls_with_openings` is produced by first generating floor slabs through shared calibration/processing steps, then extruding walls and cutting openings.

## When to Use
When starting with uncalibrated drawing fragments and needing both `floor_slabs` (from shared workflow) and `walls_with_openings` (from extrusion/cutting sequence).

## Inputs / Expected Context
- Uncalibrated east/west drawing fragments
- Starting_stock containing west_metric/east_metric calibration data
- Available_outputs including assembled_plan, wall_axes, split_axes, wall_network, room_boundaries

## Workflow
1. [reuse skill: calibrate-stitch-process-axes-trace-build | when: uncalibrated fragments need floor slabs | provides: floor_slabs, room_boundaries, wall_network]
2. Generate wall_solids via extrude_walls (requires wall_network from shared workflow)
3. Cut scheduled openings in wall_solids using cut_openings

## Verification
Confirm presence of `walls_with_openings` in inventory after execution

## Constraints / Guardrails
- Requires shared workflow to have already produced wall_network
- Cannot be used if wall_solids or floor_slabs are already precomputed
- Must follow shared workflow before extrusion/cutting steps

## Output
- walls_with_openings (wall geometry with openings)
