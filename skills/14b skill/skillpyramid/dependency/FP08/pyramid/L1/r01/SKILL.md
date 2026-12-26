---
name: dependency-fp08-r01
description: |
  Door Position Workflow with Reuse
---

# Door Position Workflow with Reuse

## Purpose
Generate door positions in model coordinates (`door_positions`) by reusing a shared wall network and room boundary generation workflow

## When to Use
When `assembled_plan` is available and metric calibration is required for door positioning

## Inputs / Expected Context
- `assembled_plan` from prior drawing registration
- `wall_axes` and `split_axes` from planar geometry processing

## Workflow
1. Calibrate the assembled plan (`calibrate_mosaic`) to establish a metric reference
2. [reuse skill: wall-network-and-room-boundary-generation | when: need wall network and room boundaries | provides: wall_network and room_boundaries]
3. Build wall footprints (`build_wall_footprints`) to define spatial boundaries
4. Resolve door positions (`resolve_door_positions`) using the calibrated plan and traced rooms

## Verification
Confirm presence of `door_positions` in confirmed inventory after all dependencies are satisfied

## Constraints / Guardrails
- Requires valid `assembled_plan` input
- Cannot proceed without prior wall network generation (`wall_network`)
- `resolve_door_positions` depends on both `room_boundaries` and calibrated metric reference

## Output
- `door_positions` (model-coordinate door placements)
