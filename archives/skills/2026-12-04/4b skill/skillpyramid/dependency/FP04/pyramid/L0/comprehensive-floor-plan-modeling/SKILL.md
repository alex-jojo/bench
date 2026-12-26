---
name: comprehensive-floor-plan-modeling
description: |
  Constructing a floor-plan model through sequential spatial decomposition and iterative refinement, integrating wall setup, room tracing, door positioning, and final output generation.
---

# Comprehensive Floor-Plan Modeling  

## Purpose  
Abstract skill for creating a unified architectural representation by decomposing spatial relationships (walls, rooms, openings) through sequential tool chains and iterative refinement.  

## When to Use  
When a floor-plan model requires spatial decomposition (walls, rooms, openings) and iterative refinement to achieve a complete architectural representation.  

## Inputs / Expected Context  
- Starting inventory: assembled_plan, metric_mosaic, wall_axes, wall_network  
- Intermediate outputs: wall_solids, room_boundaries, door_positions, walls_with_openings  
- Required deliverables: floor_slabs, walls_with_openings, complete_model  

## Workflow  
1. **Wall Setup**: Extrude walls to create solid wall structures.  
2. **Room Tracing**: Identify room boundaries and spatial relationships.  
3. **Door Positioning**: Resolve scheduled openings in model coordinates.  
4. **Opening Cutting**: Modify walls to include scheduled openings.  
5. **Floor Generation**: Create floor slabs based on room boundaries.  
6. **Final Assembly**: Combine all elements into a complete model (optional final step).  

## Verification  
Confirm all required outputs (floor_slabs, walls_with_openings, complete_model) are present in the confirmed inventory before publication.  

## Constraints / Guardrails  
- Steps must follow a fixed sequence to ensure dependencies (e.g., wall setup before room tracing).  
- No redundant processing allowed; each tool is single-use.  
- Missing intermediate outputs (e.g., door_positions) invalidate final submission.  

## Output  
A complete floor-plan model with spatially accurate walls, rooms, openings, and final outputs as specified by the work order.
