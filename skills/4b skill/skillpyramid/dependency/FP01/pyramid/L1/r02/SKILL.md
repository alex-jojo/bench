---
name: dependency-fp01-r02
description: |
  **Provisional Skill:** Coordinates floor slab generation by delegating wall modification and opening resolution to a specialized skill.
---

# Provisional Skill: Floor Slab Coordination

## Purpose
Coordinates floor slab generation by delegating wall modification and opening resolution to a specialized skill, ensuring efficient reuse of core operations.

## When to Use
When generating floor slabs for enclosed rooms after completing wall definitions, room boundaries, and opening scheduling.

## Inputs / Expected Context
- Wall axes and network definitions
- Room boundaries and floor plans
- Scheduled openings and door positions
- Assembled plan fragments (source_sheets, west_metric)

## Workflow
1. Stitch source sheets into a common frame.
2. Trace room boundaries from the assembled plan.
3. Weld coincident endpoints into a continuous wall network.
4. Split axes at intersections to define wall segments.
5. Extract wall axes for structural definition.
6. Extrude walls to full height using defined axes.
7. [reuse skill: wall_modification | when: resolving door positions, cutting openings, building floor slabs | provides: modified walls with scheduled openings and floor slabs]

## Verification
Confirm that wall modifications, openings, and floor slabs are present in the inventory and align with the model's requirements.

## Constraints / Guardrails
- Cannot repeat completed wall processing steps.
- Requires valid wall axes, network, and room boundaries for accurate modifications.
- Must follow the sequence of resolving openings before cutting them.

## Output
Modified walls with scheduled openings and floor slabs, ready for final model integration.
