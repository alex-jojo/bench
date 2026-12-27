---
name: dependency-fp01-r10
description: |
  **Provisional Skill**: Sequence of Processing Steps for Complete Floor-Plan Model with Delegated Wall Modifications
---

# Provisional Skill: Floor-Plan Model Construction

## Purpose
Execute a structured workflow to generate a complete floor-plan model by delegating wall modification tasks to a specialized skill.

## When to Use
When constructing a floor-plan model requiring wall adjustments, opening resolution, and floor slab generation, with existing wall solids and room boundaries.

## Inputs / Expected Context
- Wall solids from extrusion
- Room boundaries from tracing
- Scheduled openings and door positions

## Workflow
1. **`extrude_walls`** (generates `wall_solids`)  
2. [reuse skill: wall_modification when: resolve_door_positions provides: resolve_door_positions]  
3. [reuse skill: wall_modification when: cut_openings provides: cut_openings]  
4. **`trace_rooms`** (identifies `room_boundaries`)  
5. [reuse skill: wall_modification when: build_floor_slabs provides: build_floor_slabs]  
6. **`publish`** (finalizes the deliverable).  

## Verification
Confirm that wall modifications, openings, and floor slabs are present in the inventory and align with the model's requirements.

## Constraints / Guardrails
- Cannot repeat completed wall processing steps.
- Requires valid wall solids, room boundaries, and scheduled openings for accurate modifications.
- Must follow the sequence of resolving openings before cutting them.
- Delegates wall modification tasks to `wall_modification` for consistency and reusability.

## Output
Complete floor-plan model with modified walls, scheduled openings, and floor slabs, ready for final publication.
