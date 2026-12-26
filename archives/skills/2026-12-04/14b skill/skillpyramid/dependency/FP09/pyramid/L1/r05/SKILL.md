---
name: dependency-fp09-r05
description: |
  Provisional Skill: **Cutting Scheduled Openings in Walls**
---

# Cutting Scheduled Openings in Walls

## Purpose
Produce `walls_with_openings` by extruding walls, resolving door positions, and cutting openings in wall solids.

## When to Use
When wall footprints are established, door positions are mapped, and wall solids require scheduled openings to be cut.

## Inputs / Expected Context
- `split_axes` and `assembled_plan` (from prior structural base preparation)
- `wall_network` (from starting_stock or prior processing)

## Workflow
1. [reuse skill: process-structural-axes | when: structural base preparation | provides: processed axes and assembled plan]
2. Build wall footprints (`build_wall_footprints`) to establish foundational geometry.
3. Extrude walls (`extrude_walls`) to generate `wall_solids`.
4. Resolve door positions (`resolve_door_positions`) to map openings in model coordinates.
5. Cut openings (`cut_openings`) to produce `walls_with_openings`.

## Verification
Confirm `walls_with_openings` is present in inventory and `wall_solids` were modified without voiding the candidate.

## Constraints / Guardrails
- `cut_openings` must follow `resolve_door_positions` to ensure accurate mapping.
- Repeating `extrude_walls` after `cut_openings` is irreversible and voids the candidate.

## Output
`walls_with_openings` (wall solids with scheduled openings)
