---
name: floor-plan-sequential-construction
description: |
  Procedural schema for generating floor plans through sequential processing of wall/room components, ensuring deliverables like floor slabs, walls_with_openings, and complete_model are produced in a fixed order.
---

# Floor-Plan Sequential Construction  

## Purpose  
A procedural schema for generating floor plans through sequential processing of wall/room components, ensuring deliverables like floor slabs, walls_with_openings, and complete_model are produced in a fixed order.  

## When to Use  
When constructing floor plans requiring sequential processing of wall/room components, including axis extraction, intersection splitting, door positioning, and opening cutting.  

## Inputs / Expected Context  
- Starting stock (e.g., wall_axes, split_axes, wall_network)  
- Pre-calibrated outputs (e.g., assembled_plan, metric_mosaic)  
- Required deliverables (e.g., floor_slabs, walls_with_openings, complete_model)  

## Workflow  
1. **Extract Wall Axes** (extract_wall_axes) to define wall boundaries.  
2. **Split Intersections** (split_intersections) to refine axis intersections.  
3. **Weld Endpoints** (weld_endpoints) to create continuous wall networks.  
4. **Build Wall Footprints** (build_wall_footprints) using wall_axes and split_axes.  
5. **Trace Rooms** (trace_rooms) to define room boundaries from wall_network.  
6. **Resolve Door Positions** (resolve_door_positions) to locate openings in model coordinates.  
7. **Cut Openings** (cut_openings) to modify wall_solids with door positions.  
8. **Build Floor Slabs** (build_floor_slabs) using room_boundaries and wall_footprints.  
9. **Publish** (publish) when all deliverables (floor_slabs, walls_with_openings, complete_model) are confirmed.  

## Verification  
- Confirm all required outputs (floor_slabs, walls_with_openings, complete_model) are present in available_outputs.  
- Validate sequential processing steps were executed without irreversible failures.  

## Constraints / Guardrails  
- Single-use processing: Each step can only be applied once.  
- Order dependency: Subsequent steps depend on prior outputs (e.g., cut_openings requires door_positions).  
- No redundant processing: Only missing steps are executed.  

## Output  
A complete floor plan deliverable (complete_model) generated through sequential processing of wall/room components.
