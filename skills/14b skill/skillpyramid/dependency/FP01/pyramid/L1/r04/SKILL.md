---
name: dependency-fp01-r04
description: |
  Cut openings in wall solids to achieve deliverable using prepared plan
---

# Cut Openings in Wall Solids to Achieve Deliverable

## Purpose
Execute final step of producing wall openings by cutting scheduled openings in wall solids after plan preparation is complete

## When to Use
When deliverable explicitly requires `walls_with_openings` and plan preparation has already produced `wall_solids` and `door_positions`

## Inputs / Expected Context
- [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]
- `door_positions` (from resolve_door_positions)
- `wall_solids` (from extrude_walls)

## Workflow
1. Resolve door positions in model coordinates (resolve_door_positions)
2. Generate full-height wall solids (extrude_walls)
3. Cut scheduled openings in wall solids (cut_openings)

## Verification
Confirm presence of `walls_with_openings` in inventory

## Constraints / Guardrails
- Must be executed after plan preparation workflow completes successfully
- Requires explicit `resolve_door_positions` and `extrude_walls` execution
- Fails if `wall_solids` or `door_positions` are missing

## Output
Final deliverable with wall openings: `walls_with_openings`
