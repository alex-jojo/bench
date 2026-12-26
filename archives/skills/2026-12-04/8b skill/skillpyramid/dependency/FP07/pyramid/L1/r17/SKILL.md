---
name: dependency-fp07-r17
description: |
  Skill: Necessary Processing Sequence for Walls with Openings (reusing wall network preparation)
---

# Skill: Necessary Processing Sequence for Walls with Openings

## Purpose
Generate `walls_with_openings` by reusing the wall network preparation sequence and executing the required final steps for openings.

## When to Use
When the target deliverable is `walls_with_openings` and the inventory lacks `walls_with_openings` or its prerequisites (`wall_solids`, `door_positions`). This skill assumes the foundational wall network is already prepared.

## Inputs / Expected Context
- `assembled_plan` (from stitching fragmented sheets)
- `wall_axes` (extracted from the plan)
- `split_axes` (from splitting intersections)
- `wall_network` (from welding endpoints)
- `wall_solids` (from extruding walls)
- `door_positions` (from resolving door placements)

## Workflow
1. [reuse skill: wall-network-preparation | when: wall network prerequisites are missing | provides: wall_network, room_boundaries]
2. **Extrude Walls**: Execute `extrude_walls` to generate full-height wall solids (`wall_solids`).
3. **Resolve Door Positions**: Run `resolve_door_positions` to determine opening locations (`door_positions`).
4. **Cut Openings**: Apply `cut_openings` to create openings in wall solids using door positions.

## Verification
Confirm the presence of `walls_with_openings` in the inventory after execution. Ensure all intermediate outputs (`wall_solids`, `door_positions`) are available.

## Constraints / Guardrails
- Must be executed after wall network preparation; skipping this step voids the sequence.
- Requires `wall_solids` and `door_positions` as foundational inputs.
- Cannot be used independently of downstream tasks requiring wall openings.

## Output
- `walls_with_openings` (walls with scheduled openings)
