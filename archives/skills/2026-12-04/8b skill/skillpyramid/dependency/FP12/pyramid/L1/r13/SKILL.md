---
name: dependency-fp12-r13
description: |
  Skill: Wall Openings Workflow with Reuse
---

# Skill: Wall Openings Workflow  
## Purpose
Produce walls_with_openings by integrating door positions into wall solids.

## When to Use
When wall_solids and door_positions are available. Requires wall geometry resolved through welding or extrusion.

## Inputs / Expected Context
- wall_solids (from extrude_walls)
- wall_network (from weld_endpoints)
- Validated wall geometry ensuring no missing intersections or endpoints

## Workflow
[reuse skill: resolve-door-positions | when: wall geometry resolved (after `weld_endpoints` or `extrude_walls`) | provides: door positions]
1. Execute `resolve_door_positions` tool with available wall geometry input
2. Generate `door_positions` as output for subsequent opening operations
3. Execute `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`

## Verification
Confirm `door_positions` appears in `available_outputs` after execution. Validate `walls_with_openings` is generated through `cut_openings`.

## Constraints / Guardrails
- Requires explicit wall geometry input (network or solids)
- Cannot operate on 2D footprints or unconnected axes
- Must precede `cut_openings` in workflows requiring physical openings
- Depends on `resolve_door_positions` being available in the inventory
