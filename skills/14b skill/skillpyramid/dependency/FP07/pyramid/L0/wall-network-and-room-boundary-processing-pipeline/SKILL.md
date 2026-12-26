---
name: wall-network-and-room-boundary-processing-pipeline
description: |
  Process wall axes into room boundaries through a standardized pipeline
---

# Wall Network and Room Boundary Processing Pipeline

## Purpose
Generate intermediate artifacts (split_axes, wall_network, room_boundaries) by processing wall axes through a standardized sequence of operations required for downstream tasks like floor slabs, door positions, and wall openings.

## When to Use
When wall axes (wall_axes) and an assembled plan (assembled_plan) are available, and room boundaries (room_boundaries) are needed as input for floor slabs, door positioning, or wall network validation.

## Inputs / Expected Context
- wall_axes (from extract_wall_axes)
- assembled_plan (from stitch_sheets)
- Optional: split_axes (if pre-split from earlier processing)

## Workflow
1. [reuse skill: split_intersections | when: wall axes need intersection splitting | provides: split_axes]
2. [reuse skill: weld_endpoints | when: wall endpoints need joining | provides: wall_network]
3. [reuse skill: build_wall_footprints | when: wall network needs footprint generation | provides: wall_footprints]
4. [reuse skill: trace_rooms | when: room boundaries need identification | provides: room_boundaries]

## Verification
Confirm room_boundaries is present in the inventory after execution. All intermediate outputs (split_axes, wall_network, wall_footprints) must be explicitly tracked for downstream reuse.

## Constraints / Guardrails
- Cannot be reused if any step in the pipeline has already been completed (single-use processing)
- Requires wall_axes and assembled_plan as prerequisites
- Does not include calibration, stitching, or door positioning logic

## Output
room_boundaries (and intermediate artifacts: split_axes, wall_network, wall_footprints)
