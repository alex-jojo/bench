---
name: dependency-fp12-r17
description: |
  Provisional Skill for workflows requiring intermediate outputs but failing final validation.
---

# Dependency-FP12-R17

## Purpose
Coordinates intermediate outputs and identifies unmet requirements for final deliverables.

## When to Use
When intermediate processing steps (e.g., wall axes, room boundaries) are complete but final calibration or alignment is missing.

## Inputs / Expected Context
- Available outputs: floor_slabs, wall_solids, door_positions, wall_network, room_boundaries, split_axes
- Missing: calibrated mosaic (metric_mosaic), aligned assembled plan (assembled_plan)

## Workflow
1. Calibrate the assembled drawing (`calibrate_mosaic`) → `metric_mosaic`  
2. Extract wall axes (`extract_wall_axes`) → `wall_axes`  
3. Split intersections (`split_intersections`) → `split_axes`  
4. Weld endpoints (`weld_endpoints`) → `wall_network`  
5. Trace rooms (`trace_rooms`) → `room_boundaries`  
6. [reuse skill: resolve-door-positions | when: wall_axes, split_axes, wall_network, room_boundaries are available | provides: door_positions]  
7. Publish (`publish`) → task accepted.

## Verification
- Confirm `door_positions` align with `wall_solids` in model coordinates  
- Validate `metric_mosaic` aligns with `assembled_plan`

## Constraints / Guardrails
- Requires `calibrate_mosaic` for final alignment  
- Fails if `door_positions` misalign with wall solids  

## Output
Intermediate outputs (floor_slabs, wall_solids, door_positions) and failure diagnosis for final deliverable
