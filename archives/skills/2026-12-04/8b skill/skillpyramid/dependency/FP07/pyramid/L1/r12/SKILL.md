---
name: dependency-fp07-r12
description: |
  Resolve door positions using prepared wall network and room boundaries
---

# Door Position Resolution

## Purpose
Determine the precise locations of scheduled door openings using an established wall network and room boundaries.

## When to Use
After completing wall network preparation and room tracing, when door positions need to be calculated in model coordinates.

## Inputs / Expected Context
- `wall_network` (from welding endpoints)
- `room_boundaries` (from tracing rooms)
- `assembled_plan` (for coordinate referencing)
- `split_axes` (for intersection context)

## Workflow
[reuse skill: wall-network-preparation | when: wall_axes and split_axes are available | provides: room_boundaries]
1. **Resolve Door Positions**: Execute `resolve_door_positions` to calculate door placements based on room boundaries and wall network geometry.

## Verification
Confirm the presence of `door_positions` in the inventory after execution.

## Constraints / Guardrails
- Requires complete wall network and room boundaries as prerequisites
- Must follow wall network preparation sequence
- Cannot be used without proper coordinate referencing

## Output
- `door_positions` (model coordinates for door openings)
