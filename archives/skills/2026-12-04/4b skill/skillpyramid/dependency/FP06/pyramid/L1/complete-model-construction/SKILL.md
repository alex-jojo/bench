---
name: complete-model-construction
description: |
  A high-level workflow for integrating architectural elements into a unified model through sequential structural, spatial, and calibration processes.
---

# Complete Model Construction

## Purpose
Define a standardized procedure for assembling architectural models by sequentially processing structural components, spatial relationships, and calibration steps to achieve a complete, validated model.

## When to Use
When tasks require integrating walls, floors, doors, and spatial data into a cohesive architectural model, with validation against predefined deliverables.

## Inputs / Expected Context
- Starting stock: assembled_plan, metric_mosaic, source_sheets
- Intermediate outputs: wall_axes, split_axes, wall_network, room_boundaries, door_positions, wall_solids
- Required tools: build_wall_footprints, extrude_walls, resolve_door_positions, cut_openings, trace_rooms, build_floor_slabs, stitch_sheets

## Workflow
1. **Establish Wall Network**: Use `weld_endpoints` and `split_intersections` to form a coherent wall network from axes and footprints.  
2. **Resolve Door Positions**: Apply `resolve_door_positions` to map scheduled openings to model coordinates.  
3. **Cut Openings**: Execute `cut_openings` to modify wall solids with door placements, producing `walls_with_openings`.  
4. **Trace Rooms**: Use `trace_rooms` to identify enclosed spaces and their boundaries.  
5. **Build Floor Slabs**: Run `build_floor_slabs` to generate floor structures based on room boundaries.  
6. **Final Assembly**: Stitch fragments with `stitch_sheets` and calibrate with `calibrate_mosaic` to finalize the model.  
7. **Publish**: Confirm all deliverables (`complete_model`) are in the inventory before using `publish`.

## Verification
- All required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) must be confirmed in `available_outputs`.  
- `publish` succeeds only after every artifact in the target deliverable is validated.

## Constraints / Guardrails
- Single-use processing: No repeated or redundant steps.  
- Resource limits: Work units consumed by tool executions must not exceed available capacity.  
- Calibration: `calibrate_mosaic` or `stitch_sheets` must be used if fragments are not pre-aligned.  

## Output
A complete architectural model (`complete_model`) validated through sequential integration of structural, spatial, and calibration processes.
