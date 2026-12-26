---
name: dependency-fp07-r05
description: |
  Prepare wall openings using shared wall network preparation and specialized opening operations.
---

# Wall Openings Preparation

## Purpose
Create wall openings by first preparing a coherent wall network and then executing opening-specific operations.

## When to Use
When preparing `walls_with_openings` from calibrated sheets and an assembled plan, after ensuring wall network foundations are established.

## Inputs / Expected Context
- `assembled_plan` (from stitching fragmented sheets)
- `wall_axes` (extracted from the plan)
- `split_axes` (from splitting intersections)
- `wall_network` (from welding endpoints)

## Workflow
1. [reuse skill: wall-network-preparation | when: wall axes and split intersections are available | provides: coherent wall network and room boundaries]
2. **Extrude Walls**: Apply `extrude_walls` to generate full-height wall solids (`wall_solids`).
3. **Resolve Door Positions**: Use `resolve_door_positions` to locate openings in model coordinates, producing `door_positions`.
4. **Cut Openings**: Execute `cut_openings` to create scheduled openings in wall solids, resulting in `walls_with_openings`.

## Verification
Confirm the presence of `wall_network`, `wall_solids`, `door_positions`, and `walls_with_openings` in the inventory after execution.

## Constraints / Guardrails
- Must execute the shared preparation sequence first; skipping it invalidates the network.
- Requires `assembled_plan` and `wall_axes` as foundational inputs.
- Cannot proceed without completing the wall network preparation step.

## Output
- `walls_with_openings` (walls with scheduled openings)
