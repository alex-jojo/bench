---
name: dependency-fp07-r11
description: |
  Door Position Calibration Workflow (with shared pipeline reuse)
---

# Door Position Calibration Workflow

## Purpose
Generate model-coordinate door positions by calibrating drawing fragments and reusing a standardized wall-network/room-boundary pipeline for foundational geometry processing.

## When to Use
When source_sheets and west_metric are available, and door positions (door_positions) are required for downstream operations like wall openings or floor slabs.

## Inputs / Expected Context
- source_sheets (initially available)
- west_metric (initially available)
- east_metric (from calibrate_east_sheet)
- assembled_plan (from stitch_sheets)
- wall_axes (from extract_wall_axes)

## Workflow
1. Calibrate east and west fragments: 
   - [reuse skill: calibrate_east_sheet | when: east fragment needs calibration | provides: east_metric]
   - [reuse skill: calibrate_west_sheet | when: west fragment needs calibration | provides: west_metric]
2. Stitch fragments into a unified plan: 
   - [reuse skill: stitch_sheets | when: calibration complete | provides: assembled_plan]
3. Process wall axes through shared pipeline: 
   - [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes + assembled_plan available | provides: room_boundaries + intermediates]
4. Resolve door positions: 
   - [reuse skill: resolve_door_positions | when: room_boundaries confirmed | provides: door_positions]

## Verification
Confirm door_positions is present in inventory. Verify room_boundaries, split_axes, wall_network, and wall_footprints are explicitly tracked as intermediates from the shared pipeline.

## Constraints / Guardrails
- Requires explicit completion of pipeline intermediates before resolve_door_positions
- Cannot bypass pipeline steps (split_intersections → weld_endpoints → build_wall_footprints → trace_rooms)
- Does not include calibration, stitching, or final wall-opening logic

## Output
door_positions (with room_boundaries, split_axes, wall_network, wall_footprints as required intermediates)
