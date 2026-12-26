---
name: dependency-fp02-r07
description: |
  Ensure door_positions via generate-walls-with-openings
---

# Door Position Calibration Dependency

## Purpose
Ensure door positions are resolved in model coordinates by reusing the encapsulated wall-opening fabrication workflow, which includes resolving door positions as an intermediate step.

## When to Use
After confirming `wall_network` is available (via `weld_endpoints`) and `assembled_plan` is present in starting_stock, to ensure `door_positions` are generated for deliverables requiring them.

## Inputs / Expected Context
- `wall_network` (produced by `weld_endpoints`)
- `assembled_plan` (present in starting_stock)

## Workflow
1. [reuse skill: generate-walls-with-openings | when: wall_network confirmed | provides: door_positions]
   - This reuses the shared wall-opening fabrication workflow, which generates `door_positions` as an intermediate output during the process of creating `walls_with_openings`.

## Verification
Confirm `door_positions` is in the inventory before proceeding to publication.

## Constraints / Guardrails
- `generate-walls-with-openings` must be called after `wall_network` is confirmed.
- This skill assumes `assembled_plan` is available from starting_stock.
- Reusing `generate-walls-with-openings` consumes wall_solids and produces walls_with_openings as side outputs.

## Output
`door_positions` (model coordinates of scheduled openings)
