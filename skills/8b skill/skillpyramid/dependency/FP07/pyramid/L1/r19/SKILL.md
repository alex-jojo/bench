---
name: dependency-fp07-r19
description: |
  Skill: Door Openings Require Resolving Positions and Cutting Openings
---

# Skill: Door Openings Require Resolving Positions and Cutting Openings  
## Purpose
Create door openings by resolving their positions and cutting them into wall solids, following wall network preparation.

## When to Use
After assembling fragmented sheets and preparing the wall network, when door openings are required as prerequisites for further processing.

## Inputs / Expected Context
- `assembled_plan` (from stitching fragmented sheets)
- `wall_axes` (extracted from the plan)
- `split_axes` (from splitting intersections)
- `wall_network` (from welding endpoints)

## Workflow
1. **Prepare Wall Network**: [reuse skill: wall-network-preparation | when: wall network and room boundaries are required | provides: wall_network, room_boundaries]
2. **Resolve Door Positions**: Execute `resolve_door_positions` to determine opening locations, producing `door_positions`.
3. **Cut Openings**: Apply `cut_openings` to create openings in walls, producing `walls_with_openings`.

## Verification
Confirm the presence of `wall_network`, `room_boundaries`, `door_positions`, and `walls_with_openings` in the inventory after execution.

## Constraints / Guardrails
- Must be executed in the specified order; skipping any step voids the network or openings.
- Requires `assembled_plan` and `wall_axes` as foundational inputs.
- Cannot be used independently of downstream tasks requiring door openings.

## Output
- `walls_with_openings` (walls with scheduled openings)
