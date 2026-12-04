---
name: dependency-fp11-r04
description: |
  Extrude walls and cut openings for final output
---

# Extrude Walls and Cut Openings for Final Output

## Purpose
Produce `walls_with_openings` by extruding walls into solids and cutting scheduled openings.

## When to Use
When preparing wall geometry for final output, especially after wall axes have been processed into a network.

## Inputs / Expected Context
- `wall_axes` (from extract_wall_axes)
- `door_positions` (from resolve_door_positions)

## Workflow
1. Generate full-height wall solids using `extrude_walls` (requires `wall_axes`)
2. Locate scheduled openings in model coordinates using `resolve_door_positions`
3. Cut openings in wall solids to produce `walls_with_openings` via `cut_openings`

## Verification
Confirm `walls_with_openings` exists in inventory after execution

## Constraints / Guardrails
- Requires valid wall axes geometry
- Fails if `resolve_door_positions` is incomplete
- Cannot proceed without executing `extrude_walls` and `cut_openings`

## Output
`walls_with_openings` containing wall geometry with scheduled openings
