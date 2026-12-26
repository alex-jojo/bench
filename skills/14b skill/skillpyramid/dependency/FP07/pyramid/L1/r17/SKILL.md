---
name: dependency-fp07-r17
description: |
  Wall Opening Workflow with Shared Processing
---

# Wall Opening Workflow with Shared Processing

## Purpose
Generate wall openings by reusing a standardized pipeline for foundational geometry processing, then executing extrusion, door positioning, and cutting operations.

## When to Use
When wall_axes and assembled_plan are available, and `walls_with_openings` is required as the final output.

## Inputs / Expected Context
- wall_axes (from extract_wall_axes)
- assembled_plan (from stitch_sheets)
- Optional: split_axes (if pre-split from earlier processing)

## Workflow
1. [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes + assembled_plan available | provides: wall_footprints for extrusion]
2. Extrude walls using `extrude_walls` → produces wall_solids
3. Resolve door positions using `resolve_door_positions` → produces door_positions
4. Cut openings using `cut_openings` with wall_solids and door_positions → produces walls_with_openings

## Verification
Confirm `walls_with_openings` is present in the inventory after execution. Ensure wall_footprints (from pipeline) are available as prerequisite for `extrude_walls`.

## Constraints / Guardrails
- Cannot be reused if any step in the pipeline has already been completed (single-use processing)
- Requires wall_axes and assembled_plan as prerequisites
- Does not include calibration, stitching, or door positioning logic
- Pipeline reuse must precede `extrude_walls` to ensure wall_footprints availability

## Output
walls_with_openings
