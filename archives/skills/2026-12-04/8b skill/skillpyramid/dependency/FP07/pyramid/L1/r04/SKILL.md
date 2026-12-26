---
name: dependency-fp07-r04
description: |
  Cut openings in walls after resolving door positions using a standardized wall network preparation workflow.
---

# Cut Openings After Door Position Resolution

## Purpose
Execute the `cut_openings` operation after resolving door positions, leveraging a standardized wall network preparation workflow.

## When to Use
When producing `walls_with_openings` and the inventory lacks this output. Requires prior completion of door position resolution and wall network preparation.

## Inputs / Expected Context
- `door_positions` (from `resolve_door_positions`)
- `wall_solids` (from `extrude_walls`)
- `assembled_plan` (from `stitch_sheets`)
- `wall_axes` (from `extract_wall_axes`)

## Workflow
1. [reuse skill: wall-network-preparation | when: prepare wall network | provides: wall_network]
2. Execute `resolve_door_positions` to locate openings in model coordinates.
3. Run `cut_openings` to create openings in wall solids based on resolved door positions.

## Verification
Confirm presence of `walls_with_openings` in the inventory after execution. Validate that `cut_openings` was executed post `resolve_door_positions`.

## Constraints / Guardrails
- Must follow wall network preparation sequence to ensure valid door positioning.
- Requires complete wall solids and accurate door positions for successful execution.
- Cannot be used without prior wall network preparation.

## Output
- `walls_with_openings` (walls with door openings)
