---
name: dependency-fp05-r20
description: |
  Wall Opening Production Sequence with Wall Network Reuse
---

# Wall Opening Production Sequence with Wall Network Reuse

## Purpose
Produce `walls_with_openings` by generating wall footprints, extruding walls, and cutting openings while reusing the shared wall network preparation workflow.

## When to Use
When `walls_with_openings` is the target and `wall_footprints` is not already present in the inventory. This sequence relies on `wall_network` generated via the shared preparation workflow.

## Inputs / Expected Context
- `assembled_plan` (from `stitch_sheets`)
- `east_metric` and `west_metric` (from calibration)
- Available tools: `build_wall_footprints`, `extrude_walls`, `cut_openings`

## Workflow
1. [reuse skill: wall-network-preparation | when: wall_network not available | provides: wall_network]
2. Build wall footprints using `build_wall_footprints`
3. Generate full-height wall solids with `extrude_walls`
4. Cut scheduled openings in the wall solids using `cut_openings`

## Verification
Confirm `walls_with_openings` is present in available_outputs after execution

## Constraints / Guardrails
- Requires `wall_network` (generated via reuse or pre-existing)
- Cannot bypass `build_wall_footprints` without testing alternate paths
- `cut_openings` depends on `wall_solids` from `extrude_walls`

## Output
`walls_with_openings` (wall geometry with openings ready for final delivery)

## Unresolved Cases
- **Untested Possibility:** Could `wall_network` (from `weld_endpoints`) be repurposed to bypass `build_wall_footprints`? The evidence does not rule this out, as the starting_stock in R20 included `wall_network` but the successful path still used `build_wall_footprints`.  
- **Alternative Explanations:** The need for `build_wall_footprints` might stem from dependencies in the toolchain (e.g., `extrude_walls` requiring explicit footprints). This remains unverified without testing alternate paths.
