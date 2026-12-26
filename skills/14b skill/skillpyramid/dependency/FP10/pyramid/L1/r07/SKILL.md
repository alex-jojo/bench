---
name: dependency-fp10-r07
description: |
  Door Position Calibration Dependency with Reused Workflow
---

# Door Position Calibration Dependency

## Purpose
Ensure door positions are generated via a reusable wall-network preparation workflow before publication attempts.

## When to Use
When a work order requires `door_positions` for publication, and `assembled_plan` and `wall_axes` are confirmed in inventory.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock or `stitch_sheets`)
- `wall_axes` (from `extract_wall_axes` or starting_stock)

## Workflow
[reuse skill: wall-network-and-door-position-preparation | when: wall-network preparation needed | provides: wall_network and door_positions]

## Verification
Confirm `door_positions` is present in confirmed inventory before attempting publication.

## Constraints / Guardrails
- Must execute wall-network preparation workflow before calling `publish`
- Requires `assembled_plan` and `wall_axes` as prerequisites
- Cannot bypass `resolve_door_positions` through alternative means

## Output
- `door_positions` (model-coordinate door placements)
