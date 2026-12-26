---
name: dependency-fp02-r09
description: |
  Revised Floor-Plan Model Assembly with Shared Wall-Opening Sequence
---

# Floor-Plan Model Assembly with Shared Workflow

## Purpose
Assemble floor-plan models by reusing the standardized extrude-walls-cut-openings-sequence to generate walls_with_openings, then trace rooms and build floor slabs for final submission.

## When to Use
When preparing the complete_model deliverable and wall_network is available but walls_with_openings are not yet generated.

## Inputs / Expected Context
- wall_network (from weld_endpoints or equivalent operations)

## Workflow
1. [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network available | provides: walls_with_openings]
2. trace_rooms (room_boundaries)
3. build_floor_slabs (floor_slabs)
4. publish (complete_model)

## Verification
Confirm all of the following are in inventory:
- walls_with_openings (from shared sequence)
- room_boundaries (from trace_rooms)
- floor_slabs (from build_floor_slabs)

## Constraints / Guardrails
- Must execute extrude-walls-cut-openings-sequence before tracing rooms
- Requires sufficient work units to complete the shared sequence
- Cannot be applied if wall_network is missing
- door_positions are generated internally by the shared sequence and not required as input

## Output
complete_model (floor-plan model with walls, rooms, and slabs ready for submission)
