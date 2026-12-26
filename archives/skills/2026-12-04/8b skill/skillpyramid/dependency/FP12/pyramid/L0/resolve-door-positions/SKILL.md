---
name: resolve-door-positions
description: |
  Locate door positions in model coordinates based on wall geometry.
---

# Locate Door Positions in Model Coordinates

## Purpose
Determine the exact coordinates for scheduled door openings using resolved wall geometry.

## When to Use
After wall network formation (`weld_endpoints`) and before cutting openings (`cut_openings`). Requires wall solids (`wall_solids`) or wall network (`wall_network`) as input.

## Inputs / Expected Context
- `wall_network` (from `weld_endpoints`) or `wall_solids` (from `extrude_walls`)
- Validated wall geometry ensuring no missing intersections or endpoints

## Workflow
[reuse skill: resolve-door-positions | when: wall geometry input available | provides: door position coordinates]
1. Execute `resolve_door_positions` tool with available wall geometry input
2. Generate `door_positions` as output for subsequent opening operations

## Verification
Confirm `door_positions` appears in `available_outputs` after execution.

## Constraints / Guardrails
- Requires explicit wall geometry input (network or solids)
- Cannot operate on 2D footprints or unconnected axes
- Must precede `cut_openings` in workflows requiring physical openings

## Output
`door_positions` - Coordinates for scheduled door openings in model space
