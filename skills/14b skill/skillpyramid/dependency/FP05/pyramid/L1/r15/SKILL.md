---
name: dependency-fp05-r15
description: |
  Resolve Door Positions with Reused Wall Network Construction
---

# Resolving Door Positions with Reused Wall Network

## Purpose
Generate `door_positions` by ensuring wall geometry is first processed through a validated wall network construction workflow.

## When to Use
When resolving door positions in a plan that requires a coherent wall structure. Must follow wall network construction and wall extrusion.

## Inputs / Expected Context
- `wall_axes` (from extract_wall_axes)
- `assembled_plan` (from stitch_sheets, if needed)
- `door_schedule` (implicit in context or provided separately)

## Workflow
1. [reuse skill: wall-network-construction | when: preparing wall geometry | provides: wall_network]
2. Generate full-height wall solids using `extrude_walls` → produces `wall_solids`
3. Locate each scheduled opening in model coordinates using `resolve_door_positions` → produces `door_positions`

## Verification
Confirm `door_positions` is present in available_outputs and matches the `door_schedule`. Ensure `wall_solids` were successfully generated before resolving door positions.

## Constraints / Guardrails
- Wall network construction must complete before extruding walls.
- `door_schedule` must be available in context or explicitly provided.
- Failed `resolve_door_positions` will leave `door_positions` missing, blocking publication.

## Output
`door_positions` - Coordinates of all scheduled openings in the wall structure.
