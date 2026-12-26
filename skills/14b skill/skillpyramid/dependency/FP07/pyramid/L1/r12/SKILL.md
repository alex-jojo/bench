---
name: dependency-fp07-r12
description: |
  Door Position Workflow with Reused Pipeline
---

# Door Position Workflow with Reused Pipeline

## Purpose
Generate model-coordinate door positions by reusing a standardized wall-network-and-room-boundary processing pipeline to obtain necessary spatial context.

## When to Use
When wall axes (wall_axes) and assembled plan (assembled_plan) are available, and door positions (door_positions) are required as input for downstream operations.

## Inputs / Expected Context
- wall_axes (from extract_wall_axes)
- assembled_plan (from stitch_sheets)

## Workflow
1. Extract wall axes using `extract_wall_axes` → produces wall_axes  
2. **[reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes + assembled_plan available | provides: room_boundaries, split_axes, wall_network, wall_footprints]**  
3. Resolve door positions using `resolve_door_positions` → produces door_positions  

## Verification
Confirm door_positions is present in inventory and room_boundaries is explicitly tracked as a prerequisite for downstream validation.

## Constraints / Guardrails
- Cannot reuse pipeline if any of its internal steps (split_intersections, weld_endpoints, etc.) have already been completed  
- Requires wall_axes and assembled_plan as prerequisites  
- Does not include calibration, stitching, or floor-slab logic  

## Output
door_positions
