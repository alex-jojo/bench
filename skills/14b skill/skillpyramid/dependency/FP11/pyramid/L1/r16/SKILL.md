---
name: dependency-fp11-r16
description: |
  Wall Opening Workflow with Room Boundary Reuse
---

# Wall Opening Workflow

## Purpose
Deliver *walls_with_openings* by executing a sequence of wall construction, boundary generation, and opening placement operations.

## When to Use
When starting_stock contains `wall_network`, `split_axes`, and `assembled_plan`, and room boundaries are required for door positioning and wall cutting.

## Inputs / Expected Context
- `wall_network` (from starting_stock)
- `split_axes` (from starting_stock)
- `assembled_plan` (from starting_stock)
- `wall_axes` (from starting_stock)

## Workflow
1. **`build_wall_footprints`** to create initial wall footprints
2. **`extrude_walls`** to generate full-height wall solids using `wall_footprints` and `wall_axes`
3. **[reuse skill: generate-room-boundaries | when: room boundary generation needed | provides: room_boundaries]** to process wall network topology
4. **`resolve_door_positions`** to locate openings using `assembled_plan` and generated `room_boundaries`
5. **`cut_openings`** to finalize wall solids with door cutouts

## Verification
Confirm `walls_with_openings` exists in inventory after execution

## Constraints / Guardrails
- Requires valid non-intersecting wall network geometry
- Fails if wall topology contains gaps or self-intersections
- Cannot proceed without confirmed `split_axes` and `assembled_plan` outputs
- Door positioning depends on accurate room boundary definitions

## Output
`walls_with_openings` containing wall solids with scheduled openings positioned according to room boundaries
