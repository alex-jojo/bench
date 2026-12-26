---
name: complete-model-assembly-chain
description: |
  High-level workflow for assembling a complete architectural model through sequential dependency steps.
---

# Sequential Dependency Chain for Complete Model Assembly

## Purpose
Orchestrate the sequential execution of wall network creation, room boundary tracing, floor slab construction, and door/opening integration to achieve a complete architectural model.

## When to Use
When assembling a complete model requiring wall structures, room definitions, floor slabs, and door openings from planar drawings.

## Inputs / Expected Context
- Starting stock: `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`
- Intermediate outputs: `wall_network`, `wall_footprints`, `room_boundaries`, `wall_solids`
- Required deliverables: `floor_slabs`, `walls_with_openings`, `door_positions`

## Workflow
1. **Wall Network Foundation**  
   [reuse skill: weld_endpoints | when: wall endpoints are unjoined | provides: wall_network]  
   [reuse skill: build_wall_footprints | when: wall footprints needed | provides: wall_footprints]  

2. **Room Boundary Definition**  
   [reuse skill: trace_rooms | when: room boundaries undefined | provides: room_boundaries]  
   [reuse skill: build_floor_slabs | when: floor slabs required | provides: floor_slabs]  

3. **Wall Extrusion and Openings**  
   [reuse skill: extrude_walls | when: wall solids needed | provides: wall_solids]  
   [reuse skill: resolve_door_positions | when: door placements required | provides: door_positions]  
   [reuse skill: cut_openings | when: openings to be cut | provides: walls_with_openings]  

4. **Final Publication**  
   [reuse skill: publish | when: all artifacts present | provides: complete_model]

## Verification
Confirm all required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`) are present in `available_outputs` before invoking `publish`.

## Constraints / Guardrails
- Strict sequential execution: wall network → room boundaries → floor slabs → wall extrusion → door openings  
- Missing any prerequisite step (e.g., omitting `trace_rooms` before `build_floor_slabs`) invalidates the candidate  
- Cannot parallelize critical dependencies like `resolve_door_positions` and `cut_openings`

## Output
A fully assembled architectural model with defined rooms, floor slabs, and walls with openings, ready for publication.
