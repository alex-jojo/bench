---
name: building-floor-plan-model
description: |
  High-level guidance for assembling a floor plan model through sequential tool application and artifact reuse.
---

# Building a Floor Plan Model  

## Purpose  
Compose a complete architectural model by sequentially applying tools to generate required outputs, reusing intermediate artifacts, and finalizing with publication when all components are confirmed.  

## When to Use  
- When assembling a floor plan model requiring walls, rooms, and openings.  
- When intermediate outputs (e.g., wall networks, room boundaries) must be reused.  
- When publication depends on all required artifacts being confirmed.  

## Inputs / Expected Context  
- Starting stock: `source_sheets`, `split_axes`, `wall_axes`, `assembled_plan`.  
- Required outputs: `walls_with_openings`, `floor_slabs`, `door_positions`, `room_boundaries`.  
- Work units and calls: Sufficient for sequential tool execution.  

## Workflow  
1. **Calibrate fragments** (`calibrate_east_sheet`, `calibrate_west_sheet`) to generate `east_metric`, `west_metric`.  
2. **Stitch fragments** (`stitch_sheets`) to create `assembled_plan`.  
3. **Extract wall axes** (`extract_wall_axes`) and **split intersections** (`split_intersections`) to produce `wall_axes`, `split_axes`.  
4. **Weld endpoints** (`weld_endpoints`) to form `wall_network`.  
5. **Resolve door positions** (`resolve_door_positions`) using `wall_network` and `split_axes`.  
6. **Extrude walls** (`extrude_walls`) to generate `wall_solids`.  
7. **Cut openings** (`cut_openings`) in `wall_solids` to produce `walls_with_openings`.  
8. **Trace rooms** (`trace_rooms`) to derive `room_boundaries`.  
9. **Build floor slabs** (`build_floor_slabs`) using `room_boundaries`.  
10. **Publish** (`publish`) only when all required outputs (`walls_with_openings`, `floor_slabs`, `door_positions`, `room_boundaries`) are confirmed in the inventory.  

## Verification  
- Confirm all required outputs (`walls_with_openings`, `floor_slabs`, `door_positions`, `room_boundaries`) are present in the confirmed inventory.  
- Ensure no irreversible steps (e.g., reusing completed tools) were performed.  

## Constraints / Guardrails  
- Tools must be applied in the specified sequence to avoid missing dependencies.  
- Reuse starting stock (`source_sheets`, `split_axes`, `wall_axes`) without redundant processing.  
- Publication is only valid when all deliverables are confirmed.  

## Output  
A complete floor plan model with walls, rooms, openings, and floor slabs, ready for publication.
