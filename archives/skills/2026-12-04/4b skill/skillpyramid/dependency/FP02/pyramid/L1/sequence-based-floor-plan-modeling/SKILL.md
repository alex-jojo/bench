---
name: sequence-based-floor-plan-modeling
description: |
  A high-level framework for assembling complete floor-plan models through standardized, ordered steps.
---

# Sequence-Based Floor-Plan Modeling

## Purpose
This skill abstracts the sequential workflow of constructing floor-plan models, ensuring wall, door, and floor components are integrated in the correct order to meet deliverable requirements.

## When to Use
- When assembling floor-plan models requiring sequential wall construction, door resolution, opening cutting, and floor slab generation.
- When starting inventory includes pre-processed artifacts like `assembled_plan` or `metric_mosaic`.

## Inputs / Expected Context
- Starting inventory: `assembled_plan`, `metric_mosaic`, `source_sheets`, `wall_axes`
- Required outputs: `floor_slabs`, `walls_with_openings`, `door_positions`, `room_boundaries`

## Workflow
1. **Wall Construction**:  
   - Use `build_wall_footprints` to generate `wall_footprints`  
   - Extrude walls via `extrude_walls` to produce `wall_solids`  
2. **Door Resolution**:  
   - Resolve door positions with `resolve_door_positions` to generate `door_positions`  
3. **Opening Cutting**:  
   - Cut scheduled openings using `cut_openings` to create `walls_with_openings`  
4. **Floor Slab Generation**:  
   - Build floor slabs via `build_floor_slabs` to add `floor_slabs`  
5. **Room Tracing**:  
   - Trace rooms with `trace_rooms` to identify `room_boundaries`  
6. **Final Assembly**:  
   - Publish the complete model using `publish` after all artifacts are confirmed

## Verification
- Confirm `floor_slabs`, `walls_with_openings`, `door_positions`, and `room_boundaries` are present in the inventory  
- Ensure `publish` is called only after all required outputs are confirmed

## Constraints / Guardrails
- Steps must be executed in order; skipping `cut_openings` or `build_floor_slabs` voids the candidate  
- Starting inventory (`assembled_plan`, `metric_mosaic`) may bypass calibration steps  
- Repeating completed tools (e.g., `split_intersections`) voids the candidate  

## Output
A complete floor-plan model (`complete_model`) containing `floor_slabs`, `walls_with_openings`, `door_positions`, and `room_boundaries` in the confirmed inventory.
