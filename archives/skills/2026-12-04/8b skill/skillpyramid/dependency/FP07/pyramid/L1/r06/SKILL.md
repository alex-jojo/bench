---
name: dependency-fp07-r06
description: |
  Construct wall model with reusable network preparation and door opening sequence
---

# Wall Model Construction Sequence

## Purpose
Create a wall model with door openings by combining a reusable wall network preparation sequence with door position resolution.

## When to Use
After assembling fragmented sheets and extracting wall axes, when walls_with_openings are required as the deliverable.

## Inputs / Expected Context
- `assembled_plan` (from stitching fragmented sheets)
- `wall_axes` (extracted from the plan)
- `door_positions` (from resolving scheduled openings)

## Workflow
1. [reuse skill: wall-network-preparation | when: split_intersections | provides: split_axes, wall_network, wall_footprints, room_boundaries]
2. Resolve Door Positions: Use `resolve_door_positions` to determine the locations of scheduled openings, producing `door_positions`.
3. Cut Openings: Apply `cut_openings` to the wall solids based on door positions, resulting in `walls_with_openings`.

## Verification
Confirm the presence of `walls_with_openings` in the inventory after execution.

## Constraints / Guardrails
- Must execute the shared sequence first; skipping any step voids the network.
- Requires `assembled_plan` and `wall_axes` as foundational inputs.
- Cannot be used independently of downstream tasks requiring walls_with_openings.

## Output
- `walls_with_openings` (walls with door openings)
