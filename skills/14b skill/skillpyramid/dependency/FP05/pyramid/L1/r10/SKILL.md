---
name: dependency-fp05-r10
description: |
  Extrude Walls and Cut Openings for Final Deliverable
---

# Extrude Walls and Cut Openings for Final Deliverable

## Purpose
Produce `walls_with_openings` by extruding walls, resolving door positions, and cutting openings, relying on a pre-prepared wall network.

## When to Use
When the target is `walls_with_openings` and `wall_network` is confirmed in the inventory.

## Inputs / Expected Context
- `wall_network` (from wall-network-preparation)
- Available tools: `extrude_walls`, `resolve_door_positions`, `cut_openings`

## Workflow
1. [reuse skill: wall-network-preparation | when: wall geometry assembly | provides: connected wall network]
2. Generate full-height wall solids using `extrude_walls` (producing `wall_solids`)
3. Locate scheduled openings in model coordinates with `resolve_door_positions` (producing `door_positions`)
4. Cut openings in wall solids using `cut_openings` (producing `walls_with_openings`)

## Verification
Confirm `walls_with_openings` is present in available_outputs after execution

## Constraints / Guardrails
- Must be executed after `wall_network` is confirmed (single-use processing)
- `trace_rooms` is not required and may conflict if executed prematurely
- Requires valid `wall_network` with connected endpoints

## Output
`walls_with_openings` (wall solids with scheduled openings ready for delivery)
