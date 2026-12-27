---
name: dependency-fp01-r18
description: |
  **Provisional Skill:** Delegates wall modification operations to the canonical "wall_modification" skill to generate walls_with_openings from starting inventory.
---

# Provisional Skill: Dependency FP01 R18

## Purpose
Delegate wall modification workflows to the canonical "wall_modification" skill to produce walls_with_openings from starting inventory.

## When to Use
When generating walls_with_openings through coordinated wall modification, opening resolution, and floor slab creation.

## Inputs / Expected Context
- Wall axes and network definitions
- Room boundaries and floor plans
- Scheduled openings and door positions

## Workflow
1. [reuse skill: wall_modification | when: wall modification required | provides: modified walls with openings and floor slabs]

## Verification
Confirm that walls_with_openings are present in the inventory and align with the model's requirements.

## Constraints / Guardrails
- Cannot repeat completed wall processing steps
- Requires valid wall axes, network, and room boundaries for accurate modifications
- Must follow the sequence of resolving openings before cutting them

## Output
Modified walls with scheduled openings and floor slabs, ready for final model integration.
