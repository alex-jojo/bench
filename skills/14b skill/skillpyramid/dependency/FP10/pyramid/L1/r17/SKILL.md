---
name: dependency-fp10-r17
description: |
  Integrate wall openings for floor-plan completion using prepared wall network and door positions
---

# Wall Opening Integration for Floor-Plan Completion

## Purpose
Provide a workflow to cut scheduled openings in walls after preparing the wall network and resolving door positions, ensuring `walls_with_openings` are available for publication.

## When to Use
When generating a `complete_model` requiring *room floors and walls with scheduled door openings*, and after wall network and door position preparation is complete.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock or `stitch_sheets`)
- `wall_axes` (from `extract_wall_axes` or starting_stock)
- `wall_network` and `door_positions` (from `wall-network-and-door-position-preparation`)

## Workflow
1. [reuse skill: wall-network-and-door-position-preparation | when: wall preparation needed | provides: wall network and door positions]
2. **Generate full-height wall solids** (`extrude_walls`) to create 3D wall geometry.
3. **Cut scheduled openings** (`cut_openings`) in the wall solids using resolved door positions.

## Verification
Confirm that `walls_with_openings` is present in the confirmed inventory after execution.

## Constraints / Guardrails
- Must execute `cut_openings` after `extrude_walls` and `resolve_door_positions` (via reuse).
- Single-use operations; repeating steps voids the only candidate.
- Requires `assembled_plan` and `wall_axes` as prerequisites for wall network preparation.

## Output
- `walls_with_openings` (walls with scheduled door openings)
