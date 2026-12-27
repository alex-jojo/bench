---
name: dependency-fp01-r16
description: |
  **Provisional Skill:** This skill coordinates wall modifications by delegating to the wall_modification skill for resolving door positions, cutting openings, and building floor slabs.
---

# Wall Modification Coordination

## Purpose
Coordinate wall modifications by leveraging the wall_modification skill for core operations.

## When to Use
When integrating wall adjustments, opening resolutions, and floor slab generation into a larger architectural workflow.

## Inputs / Expected Context
- Wall axes and network definitions
- Room boundaries and floor plans
- Scheduled openings and door positions

## Workflow
1. [reuse skill: wall_modification | when: resolve_door_positions | provides: resolve_door_positions]
2. [reuse skill: wall_modification | when: cut_openings | provides: cut_openings]
3. [reuse skill: wall_modification | when: build_floor_slabs | provides: build_floor_slabs]

## Verification
Confirm that wall modifications, openings, and floor slabs are present in the inventory and align with the model's requirements.

## Constraints / Guardrails
- Cannot repeat completed wall processing steps.
- Requires valid wall axes, network, and room boundaries for accurate modifications.
- Must follow the sequence of resolving openings before cutting them.

## Output
Modified walls with scheduled openings and floor slabs, ready for final model integration.
