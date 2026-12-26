---
name: sequential-floor-plan-construction
description: |
  A structured workflow for assembling a floor-plan model through sequential processing of walls, rooms, and openings in a hierarchical manner.
---

# Sequential Floor-Plan Construction  

## Purpose  
A structured workflow for assembling a floor-plan model by sequentially processing wall axes, room boundaries, floor slabs, and openings in a hierarchical manner.  

## When to Use  
When constructing a floor-plan model requiring sequential processing of walls, rooms, and openings, with dependencies on wall-axis data, room boundaries, and calibrated plan fragments.  

## Inputs / Expected Context  
- Starting stock with wall-axis data (wall_axes, split_axes)  
- Initial plan fragments (assembled_plan, metric_mosaic)  
- Calibrated sheet data (east_metric, west_metric)  
- Room boundary data (room_boundaries)  
- Wall network data (wall_network)  

## Workflow  
1. **Wall Axis Preparation**: Use `split_intersections` and `extract_wall_axes` to define wall axes.  
2. **Wall Network Formation**: Apply `weld_endpoints` to create a connected wall network.  
3. **Room Boundary Tracing**: Execute `trace_rooms` to identify room boundaries.  
4. **Floor Slab Generation**: Use `build_floor_slabs` to create floor slabs tied to room boundaries.  
5. **Wall Footprint Construction**: Apply `build_wall_footprints` to define wall footprints.  
6. **Wall Extrusion**: Generate full-height wall solids via `extrude_walls`.  
7. **Opening Cutting**: Execute `cut_openings` to incorporate scheduled openings.  
8. **Door Position Resolution**: Use `resolve_door_positions` to locate door openings in model coordinates.  
9. **Final Assembly**: Publish the complete model using `publish` after all artifacts are confirmed.  

## Verification  
Confirm all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `door_positions`, `assembled_plan`) are present in the confirmed inventory before submission.  

## Constraints / Guardrails  
- Steps must be executed in order; prior steps cannot be skipped or repeated.  
- Single-use processing prevents reusing completed operations.  
- Calibration steps (`stitch_sheets`, `calibrate_mosaic`) are optional if starting stock includes assembled plans.  
- Missing intermediate outputs (e.g., `wall_network`) void the candidate.  

## Output  
A complete floor-plan model with integrated walls, rooms, openings, and calibrated fragments, ready for submission.
