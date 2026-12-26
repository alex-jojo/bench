---
name: dependency-fp07-r20
description: |
  Door Position Workflow with Reused Pipeline
---

# Door Position Workflow with Reused Pipeline

## Purpose
Generate door positions by reusing a standardized wall network and room boundary processing pipeline, then mapping openings to model coordinates.

## When to Use
When wall_axes (from extract_wall_axes) and assembled_plan (from stitch_sheets) are available, and door_positions are needed for downstream tasks.

## Inputs / Expected Context
- wall_axes (from extract_wall_axes)
- assembled_plan (from stitch_sheets)

## Workflow
1. [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes and assembled_plan available | provides: room_boundaries and intermediate artifacts]
2. Resolve door positions in model coordinates using `resolve_door_positions` → produces door_positions

## Verification
Confirm door_positions is present in the inventory. The shared pipeline's intermediate outputs (split_axes, wall_network, wall_footprints) must be explicitly tracked for downstream reuse.

## Constraints / Guardrails
- Cannot be reused if the shared pipeline has already been completed (single-use processing)
- Requires wall_axes and assembled_plan as prerequisites
- Does not include calibration, stitching, or room boundary validation logic

## Output
door_positions (dependent on room_boundaries from shared pipeline)
