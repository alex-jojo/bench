---
name: dependency-fp03-r05
description: |
  Wall Model Assembly with Openings using shared calibration workflow
---

# Wall Model Assembly with Openings

## Purpose
Assemble wall models with openings by reusing a shared calibration workflow and adding door position resolution and cutting logic

## When to Use
When starting with wall_footprints and uncalibrated drawing fragments (source_sheets), and needing to produce walls_with_openings through extrusion and cutting

## Inputs / Expected Context
- wall_footprints (from starting_stock)
- Uncalibrated east/west drawing fragments (source_sheets)
- Calibration data (west_metric/east_metric) for fragments

## Workflow
1. [reuse skill: calibrate-stitch-process-axes-trace-build | when: need floor slabs and room boundaries | provides: floor_slabs, room_boundaries, split_axes]
2. extrude_walls (generate wall_solids from wall_footprints)
3. resolve_door_positions (locate openings using room_boundaries from shared workflow)
4. cut_openings (create openings in wall_solids using door_positions)

## Verification
Confirm presence of walls_with_openings in inventory after execution

## Constraints / Guardrails
- Requires uncalibrated drawing fragments and calibration data in starting_stock
- Cannot be used if wall_solids or door_positions are already precomputed
- Depends on shared workflow's room_boundaries for door position resolution

## Output
- walls_with_openings (wall geometry with openings)
