---
name: dependency-fp11-r12
description: |
  Provisional Skill: Door Position Resolution Workflow
---

# Door Position Resolution Workflow

## Purpose
Resolve door positions by processing wall axes through intersection splitting, room boundary generation, and coordinate mapping.

## When to Use
When resolving door positions in an assembled plan with calibrated fragments, after wall axes extraction and intersection splitting.

## Inputs / Expected Context
- `assembled_plan` (from stitch_sheets)
- `east_metric` and `west_metric` (from calibration)
- `wall_axes` (from extract_wall_axes)
- `split_axes` (from split_intersections)

## Workflow
1. Extract wall axes using `extract_wall_axes` to define structural lines.
2. Split intersections using `split_intersections` to handle planar crossings.
3. [reuse skill: generate-room-boundaries | when: wall network processing | provides: room boundaries]
4. Resolve door positions using `resolve_door_positions` to map openings to model coordinates.

## Verification
Confirm `door_positions` exists in inventory after execution.

## Constraints / Guardrails
- Requires valid `assembled_plan` and calibrated metrics (`east_metric`, `west_metric`) from starting_stock.
- Cannot re-run `extract_wall_axes` or `split_intersections` after initial execution.
- Fails if wall network is incomplete or self-intersecting.

## Output
`door_positions` containing model coordinates for scheduled openings
