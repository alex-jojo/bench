---
name: dependency-fp05-r04
description: |
  Deliver walls with openings requires `extrude_walls` and `cut_openings` after wall network construction
---

# Deliver Walls with Openings

## Purpose
Generate `walls_with_openings` by extruding walls into solids and cutting scheduled openings, requiring a validated wall network.

## When to Use
When the deliverable is `walls_with_openings` and the wall network is not already present in starting_stock.

## Inputs / Expected Context
- `wall_axes` (from extract_wall_axes)
- `door_positions` (from resolve_door_positions)

## Workflow
1. [reuse skill: wall-network-construction | when: preparing wall geometry | provides: wall_network]
2. Generate full-height wall solids using `extrude_walls` (requires `wall_network`) → produces `wall_solids`
3. Cut scheduled openings in the wall solids using `cut_openings` (requires `wall_solids` and `door_positions`) → produces `walls_with_openings`

## Verification
Confirm `walls_with_openings` is present in available_outputs and validated as the final deliverable.

## Constraints / Guardrails
- Must execute `extrude_walls` before `cut_openings`; reversing order produces invalid geometry.
- Cannot reuse incomplete or unvalidated `wall_axes` or `door_positions`.
- Output is irreversibly consumed by downstream operations like `publish`.

## Output
`walls_with_openings` - A complete set of wall solids with scheduled openings cut.
