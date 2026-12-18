---
name: resolve-door-positions-cut-openings-workflow
description: |
  Sequential workflow to produce walls_with_openings via extrude_walls → resolve_door_positions → cut_openings
---

# Wall Openings Workflow

## Purpose
Generate walls_with_openings by extruding walls, resolving door positions, and cutting openings in sequence.

## When to Use
- Target deliverable is walls_with_openings
- Inventory includes wall_footprints, assembled_plan, and metric_mosaic
- Requires sequential execution of wall extrusion, door resolution, and opening cuts

## Inputs / Expected Context
- wall_footprints (from build_wall_footprints)
- assembled_plan (from stitch_sheets)
- metric_mosaic (from calibrate_mosaic)
- Starting stock includes source_sheets and split_axes

## Workflow
1. **Extrude walls**: Execute extrude_walls to produce wall_solids
2. **Resolve door positions**: Use resolve_door_positions to generate door_positions from wall_solids and assembled_plan
3. **Cut openings**: Apply cut_openings to wall_solids using door_positions to create walls_with_openings
4. **Validate outputs**: Confirm walls_with_openings is in available_outputs before publishing

## Verification
- Check for presence of walls_with_openings in available_outputs
- Ensure all intermediate outputs (wall_solids, door_positions) are present
- Confirm no voided candidates from missing prerequisites

## Constraints / Guardrails
- Must execute extrude_walls before resolve_door_positions
- Requires assembled_plan and wall_solids as prerequisites
- Cannot omit cut_openings after resolving door positions
- Failure to include wall_footprints or split_axes voids the candidate

## Output
walls_with_openings generated from wall_solids with resolved door positions
