---
name: dependency-fp07-r11
description: |
  Resolve door positions by leveraging wall network preparation and extrusion workflows
---

# Door Position Resolution with Wall Network Preparation

## Purpose
Locate door positions by first preparing a wall network and extruding walls to create openings, ensuring prerequisite dependencies are met through reusable operations.

## When to Use
When resolving door positions requires a fully prepared wall network and extruded wall solids, after assembling fragmented plans and extracting wall axes.

## Inputs / Expected Context
- `assembled_plan` (from stitching fragmented sheets)
- `wall_axes` (extracted from the plan)
- Available work units for extrusion and opening operations

## Workflow
[reuse skill: wall-network-preparation | when: wall axes are available | provides: coherent wall network]
1. **Extrude Walls**: Apply `extrude_walls` to generate full-height wall solids (`wall_solids`).
2. **Cut Openings**: Use `cut_openings` to create scheduled openings in the wall solids, producing `walls_with_openings`.
3. **Resolve Positions**: Execute `resolve_door_positions` to determine door placements in model coordinates using the openings.

## Verification
Confirm the presence of `wall_solids`, `walls_with_openings`, and successful door position calculation in the inventory.

## Constraints / Guardrails
- Requires prior execution of wall network preparation steps.
- Must have sufficient work units for extrusion operations.
- Cannot proceed without valid wall solids or openings.

## Output
- `door_positions` (resolved door placements in model coordinates)
