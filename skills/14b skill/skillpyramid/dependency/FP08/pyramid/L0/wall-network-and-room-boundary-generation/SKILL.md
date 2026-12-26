---
name: wall-network-and-room-boundary-generation
description: |
  Generate connected wall framework and room boundaries from planar geometry
---

# Wall Network and Room Boundary Generation  

## Purpose  
Create a connected wall network and define room boundaries from planar axes data for subsequent operations like door positioning, floor slabs, and wall openings  

## When to Use  
When wall axes (`wall_axes`) and split axes (`split_axes`) are available to derive structural networks and room enclosures  

## Inputs / Expected Context  
- `wall_axes` from extracted planar geometry  
- `split_axes` from intersection processing  

## Workflow  
[reuse skill: wall-network-and-room-boundary-generation | when: wall axes and split axes are available | provides: connected wall network and room boundaries]  
1. Extract wall axes across the plan (`extract_wall_axes`)  
2. Split axes at crossings and junctions (`split_intersections`)  
3. Join coincident endpoints into a wall network (`weld_endpoints`)  
4. Identify enclosed rooms and their boundaries (`trace_rooms`)  

## Verification  
Confirm presence of both `wall_network` and `room_boundaries` in confirmed inventory  

## Constraints / Guardrails  
- Requires valid `wall_axes` input  
- Cannot proceed without prior axis splitting (`split_intersections`)  
- Outputs are prerequisites for door positioning, floor slabs, and wall openings  

## Output  
- `wall_network` (connected structural framework)  
- `room_boundaries` (enclosed spatial definitions)
