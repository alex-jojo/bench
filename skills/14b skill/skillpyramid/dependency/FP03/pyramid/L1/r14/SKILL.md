---
name: dependency-fp03-r14
description: |
  Assemble floor-plan model with room boundaries and wall openings
---

# Floor-Plan Model Assembly  

## Purpose  
Generate a complete floor-plan model with room boundaries, floor slabs, and walls-with-openings using pre-assembled plans and metrics.  

## When to Use  
When a wall network (`wall_network`) is available and room boundaries (`room_boundaries`) are required as input for `build_floor_slabs`, alongside pre-existing `assembled_plan` and `split_axes` from starting_stock.  

## Inputs / Expected Context  
- Confirmed `wall_network` from prior wall processing (e.g., `weld_endpoints`)  
- Pre-existing `assembled_plan` and `split_axes` in starting_stock  
- Valid `east_metric`/`west_metric` from starting_stock  

## Workflow  
1. Execute `build_wall_footprints` to generate wall footprints.  
2. Use `extrude_walls` to create `wall_solids` from footprints.  
3. [reuse skill: trace-rooms-for-room-boundaries | when: wall-network-available | provides: room-boundaries] to produce `room_boundaries`.  
4. Run `build_floor_slabs` using `room_boundaries` as input.  
5. Execute `resolve_door_positions` to locate openings in model coordinates.  
6. Apply `cut_openings` to `wall_solids` to generate `walls_with_openings`.  
7. Submit via `publish` when `floor_slabs` and `walls_with_openings` are confirmed.  

## Verification  
- Confirm `room_boundaries` is present after step 3.  
- Ensure `floor_slabs` and `walls_with_openings` are available before submission.  

## Constraints / Guardrails  
- Repeating `trace_rooms` on the same `wall_network` voids the candidate.  
- Requires valid `wall_network` input; invalid geometry may produce incorrect boundaries.  
- `assembled_plan` and `split_axes` must be pre-existing in starting_stock.  

## Output  
Complete `complete_model` with `floor_slabs` and `walls_with_openings`, ready for submission.
