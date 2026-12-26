---
name: dependency-fp07-r08
description: |
  Room Boundary Tracing via Shared Pipeline
---

# Room Boundary Tracing via Shared Pipeline

## Purpose
Generate room boundaries (`room_boundaries`) for floor slab production by reusing the standardized wall-network-and-room-boundary-processing-pipeline.

## When to Use
When wall axes (`wall_axes`) and an assembled plan (`assembled_plan`) are available, and room boundaries (`room_boundaries`) are needed for downstream floor slab generation.

## Inputs / Expected Context
- wall_axes (from extract_wall_axes)
- assembled_plan (from stitch_sheets)

## Workflow
1. [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes + assembled_plan available | provides: room_boundaries]
2. Verify room_boundaries is present in inventory before invoking `build_floor_slabs`

## Verification
Confirm room_boundaries is present in the inventory after execution. All intermediate outputs (split_axes, wall_network, wall_footprints) must be explicitly tracked for downstream reuse.

## Constraints / Guardrails
- Cannot be reused if any step in the pipeline has already been completed (single-use processing)
- Requires wall_axes and assembled_plan as prerequisites
- Does not include calibration, stitching, or door positioning logic

## Output
room_boundaries (and intermediate artifacts: split_axes, wall_network, wall_footprints)
