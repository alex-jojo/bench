---
name: dependency-fp07-r07
description: |
  Door Position Calibration Workflow with Shared Pipeline
---

# Door Position Calibration Workflow

## Purpose
Generate door positions in model coordinates by reusing the standardized wall network and room boundary processing pipeline, then executing door position resolution.

## When to Use
When wall axes (wall_axes) and an assembled plan (assembled_plan) are available, and door positions (door_positions) are needed for publication.

## Inputs / Expected Context
- wall_axes (from extract_wall_axes)
- assembled_plan (from stitch_sheets)

## Workflow
1. [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes and assembled_plan available | provides: split_axes, wall_network, room_boundaries, wall_footprints]
2. Execute `resolve_door_positions` using wall_network as input → produces door_positions

## Verification
Confirm door_positions is present in the inventory before calling publish. Verify pipeline outputs (split_axes, wall_network, room_boundaries) are explicitly tracked for downstream reuse.

## Constraints / Guardrails
- Cannot be reused if pipeline has already been completed (single-use processing)
- Requires wall_axes and assembled_plan as prerequisites
- resolve_door_positions must be executed explicitly after pipeline completion

## Output
door_positions (and intermediate artifacts: split_axes, wall_network, room_boundaries, wall_footprints)
