---
name: dependency-fp11-r19
description: |
  Provisional Skill: Assemble Floor-Plan Model
---

# Assemble Floor-Plan Model

## Purpose
Assemble a complete floor-plan model by calibrating fragments, processing wall geometry, and generating structural elements.

## When to Use
When constructing a validated floor-plan model requiring room boundaries, wall solids with openings, and floor slabs.

## Inputs / Expected Context
- `assembled_plan` (from stitch_sheets)
- `wall_axes` (from extract_wall_axes)
- `split_axes` (from split_intersections)
- `metric_mosaic` (from calibrate_mosaic)

## Workflow
1. Calibrate east/west fragments using `calibrate_east_sheet` and `calibrate_west_sheet`
2. Stitch fragments into a common frame using `stitch_sheets`
3. Extract wall axes from the plan using `extract_wall_axes`
4. [reuse generate-room-boundaries | when: wall_network available | provides: room_boundaries]
5. Build floor slabs using `build_floor_slabs` (requires room_boundaries)
6. Extrude walls into full-height solids using `extrude_walls`
7. Locate door positions in model coordinates using `resolve_door_positions`
8. Cut openings in wall solids using `cut_openings` to produce `walls_with_openings`

## Verification
Confirm presence of:
- `floor_slabs` (from build_floor_slabs)
- `walls_with_openings` (from cut_openings)
- `room_boundaries` (from generate-room-boundaries)

## Constraints / Guardrails
- Requires valid `assembled_plan` with calibrated fragments
- `build_floor_slabs` must follow `room_boundaries` generation
- `cut_openings` depends on `resolve_door_positions` output
- Cannot proceed without confirmed `metric_mosaic` from calibration

## Output
Complete floor-plan model with:
- `floor_slabs`
- `walls_with_openings`
- `room_boundaries`
