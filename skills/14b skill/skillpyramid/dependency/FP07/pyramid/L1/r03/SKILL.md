---
name: dependency-fp07-r03
description: |
  Door Position Resolution Workflow with Reused Wall Processing Pipeline
---

# Door Position Resolution Workflow

## Purpose
Resolve door positions in a floor plan by leveraging a standardized wall network and room boundary processing pipeline, then applying position logic specific to door elements.

## When to Use
When wall_axes, assembled_plan, and fragment calibrations (east_metric, west_metric) are available, and the goal is to deliver door_positions via resolve_door_positions.

## Inputs / Expected Context
- wall_axes (from extract_wall_axes)
- assembled_plan (from stitch_sheets)
- east_metric and west_metric (from calibrate_east_sheet and calibrate_west_sheet)
- Optional: pre-split wall axes (split_axes) if available

## Workflow
1. [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes and assembled_plan available | provides: room_boundaries, split_axes, wall_network, wall_footprints]
2. Align door positions with room boundaries and assembled_plan calibrations using resolve_door_positions → produces door_positions

## Verification
Confirm door_positions is present in the inventory. Ensure room_boundaries (from the reused pipeline) is available as input for resolve_door_positions.

## Constraints / Guardrails
- Cannot be reused if wall-network-and-room-boundary-processing-pipeline has already been completed (single-use processing)
- Requires wall_axes, assembled_plan, and calibrations as prerequisites
- Does not include wall network construction or room boundary generation logic

## Output
door_positions
