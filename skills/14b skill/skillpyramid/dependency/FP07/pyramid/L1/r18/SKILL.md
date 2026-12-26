---
name: dependency-fp07-r18
description: |
  Floor Slab Delivery Workflow with Shared Pipeline Reuse
---

# Floor Slab Delivery Workflow

## Purpose
Deliver floor slabs for enclosed rooms by reusing a standardized wall network and room boundary processing pipeline, then generating slabs from the resulting room boundaries.

## When to Use
When wall axes (wall_axes) and an assembled plan (assembled_plan) are available, and floor slabs (floor_slabs) are required for delivery via `publish`.

## Inputs / Expected Context
- wall_axes (from extract_wall_axes)
- assembled_plan (from stitch_sheets)
- Optional: split_axes (if pre-split from earlier processing)

## Workflow
[reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes + assembled_plan available | provides: room_boundaries]
- Use `build_floor_slabs` on `room_boundaries` → produces `floor_slabs`
- Submit via `publish` when `floor_slabs` is confirmed in inventory

## Verification
Confirm `floor_slabs` is present in inventory after execution. Ensure `room_boundaries` was successfully generated via the reused pipeline.

## Constraints / Guardrails
- Requires wall_axes and assembled_plan as prerequisites
- Cannot be reused if the shared pipeline has already been completed
- Does not include calibration, stitching, or door positioning logic
- Unresolved: Could `trace_rooms` use `wall_network` directly instead of `wall_footprints`?

## Output
floor_slabs
