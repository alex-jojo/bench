---
name: floor-plan-model-construction-with-walls-doors-and-floor-slabs
description: |
  A canonical skill for constructing floor-plan models with walls, doors, and floor slabs through sequential spatial processing of spatial data.
---

# Floor-Plan Model Construction with Walls, Doors, and Floor Slabs  

## Purpose  
This skill abstracts the procedural schema for constructing floor-plan models that include walls, door openings, and floor slabs through sequential processing of spatial data.  

## When to Use  
When a floor-plan model requires walls, door openings, and floor slabs, and the starting inventory includes assembled_plan and metric_mosaic.  

## Inputs / Expected Context  
- Starting inventory: assembled_plan, metric_mosaic  
- Preprocessed wall axes, split intersections, and wall network  
- Scheduled door positions and room boundaries  

## Workflow  
1. **Extract wall axes** to define structural framework  
2. **Split intersections** to resolve junctions  
3. **Weld endpoints** to form continuous wall network  
4. **Build wall footprints** and **extrude walls** to create solids  
5. **Trace rooms** to identify boundaries  
6. **Resolve door positions** to locate openings  
7. **Cut openings** in walls to accommodate doors  
8. **Build floor slabs** for enclosed rooms  
9. **Publish** the complete model when all artifacts are confirmed  

## Verification  
- Confirm presence of: wall_network, wall_solids, door_positions, walls_with_openings, floor_slabs  
- Ensure final publication occurs only after all required outputs are in confirmed inventory  

## Constraints / Guardrails  
- Sequential processing required (no skipped steps)  
- Single-use tools: no repeating completed operations  
- Final publication depends on complete assembly of all components  

## Output  
A validated floor-plan model containing walls, door openings, and floor slabs, ready for export.
