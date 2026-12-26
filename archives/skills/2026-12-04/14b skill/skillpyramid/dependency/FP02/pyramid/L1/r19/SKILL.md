---
name: dependency-fp02-r19
description: |
  Delegate to extrude-walls-cut-openings-sequence to produce walls_with_openings
---

# Cut Openings in Wall Solids After Extrusion

## Purpose
Delegate to the extrude-walls-cut-openings-sequence atomic operation to generate walls_with_openings as required by the work order.

## When to Use
When the inventory contains wall_network and door_positions, and walls_with_openings is required for submission.

## Inputs / Expected Context
- wall_network (from weld_endpoints or similar operations)
- door_positions (from resolve_door_positions or similar operations)

## Workflow
1. [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network and door_positions available | provides: walls_with_openings]

## Verification
Confirm walls_with_openings is in the inventory after executing the sequence.

## Constraints / Guardrails
- Must execute extrude-walls-cut-openings-sequence before attempting submission
- Requires sufficient work units to complete the sequence
- Cannot be applied if wall_network or door_positions are missing

## Output
walls_with_openings (wall solids with scheduled openings cut)
