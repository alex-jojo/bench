---
name: dependency-fp07-r05
description: |
  Wall Model Assembly Workflow with Shared Pipeline
---

# Wall Model Assembly Workflow with Shared Pipeline

## Purpose
Assemble wall models with openings by reusing a standardized pipeline for wall network and room boundary processing, then executing task-specific operations for door positioning and openings.

## When to Use
When calibrating east/west fragments, stitching sheets, and preparing wall models with openings. Requires wall_axes and assembled_plan as prerequisites.

## Inputs / Expected Context
- East/west drawing fragments (from calibration)
- wall_axes (from extract_wall_axes)
- assembled_plan (from stitch_sheets)

## Workflow
1. Calibrate east and west fragments using `calibrate_east_sheet` and `calibrate_west_sheet` → produces east_metric, west_metric
2. Stitch calibrated fragments into a unified plan using `stitch_sheets` → produces assembled_plan
3. [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes + assembled_plan available | provides: wall_network + room_boundaries]
4. Generate wall solids using `extrude_walls` (requires wall_network) → produces wall_solids
5. Locate door positions using `resolve_door_positions` → produces door_positions
6. Cut openings in wall solids using `cut_openings` → produces walls_with_openings

## Verification
Confirm `walls_with_openings` is present in inventory. Verify pipeline intermediates (split_axes, wall_network, wall_footprints) are available for reuse by dependent skills.

## Constraints / Guardrails
- Pipeline reuse must occur before extrude_walls (requires wall_network)
- Cannot reuse pipeline if any step (split_intersections, weld_endpoints, etc.) has already been completed
- Door positioning and cutting operations are task-specific and not included in the shared pipeline

## Output
walls_with_openings (and pipeline intermediates: split_axes, wall_network, wall_footprints)
