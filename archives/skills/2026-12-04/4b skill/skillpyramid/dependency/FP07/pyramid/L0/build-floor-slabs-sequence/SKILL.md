---
name: build-floor-slabs-sequence
description: |
  Sequential assembly of floor slabs via integrated drawing processing
---

# Sequential Assembly of Floor Slabs via Integrated Drawing Processing

## Purpose
Establish a canonical workflow for generating floor slabs through coordinated drawing processing steps.

## When to Use
When building floor slabs requires integrated processing of multiple drawing fragments and spatial relationships.

## Inputs / Expected Context
- assembled_plan (from stitch_sheets)
- wall_axes (from starting_stock)
- east_metric and west_metric (from starting_stock)
- source_sheets (from starting_stock)

## Workflow
1. Stitch fragments to create assembled_plan using stitch_sheets
2. Extract wall axes from assembled_plan using extract_wall_axes
3. Split intersections to refine wall axes using split_intersections
4. Weld endpoints to create continuous wall network using weld_endpoints
5. Build wall footprints from wall network and axes using build_wall_footprints
6. Trace rooms to define boundaries using trace_rooms
7. Build floor slabs using room boundaries and wall footprints

## Verification
Confirm floor_slabs is in confirmed inventory and all prerequisite outputs (assembled_plan, wall_network, room_boundaries, wall_footprints) are present.

## Constraints / Guardrails
- Single-use processing: Each tool may only be executed once
- Prerequisite order: stitch_sheets must precede extract_wall_axes
- No repeated processing: Cannot re-run completed tools
- Coordinate alignment: All steps must maintain spatial consistency

## Output
floor_slabs (final output of the sequential processing sequence)
