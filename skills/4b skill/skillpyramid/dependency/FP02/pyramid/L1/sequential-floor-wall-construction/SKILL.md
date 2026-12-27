---
name: sequential-floor-wall-construction
description: |
  A structured workflow for completing architectural floor plans by sequentially constructing floor and wall components, ensuring alignment, calibration, and final assembly.
---

# Sequential Floor-Wall Construction  

## Purpose  
A high-level pattern for architectural floor plan completion, involving sequential calibration, wall framework, door openings, and final assembly.  

## When to Use  
- When a floor plan requires precise alignment of walls, doors, and floors.  
- When calibration of assembled fragments is necessary before structural processing.  
- When wall networks and room boundaries must be defined before finalizing floor slabs.  

## Inputs / Expected Context  
- Starting stock: `assembled_plan`, `metric_mosaic`, `wall_axes`, `split_axes`.  
- Required outputs: `floor_slabs`, `walls_with_openings`, `door_positions`, `room_boundaries`.  

## Workflow  
1. **Calibrate the mosaic** (`calibrate_mosaic`) to align fragments.  
2. **Extract wall axes** (`extract_wall_axes`) and **split intersections** (`split_intersections`).  
3. **Weld endpoints** (`weld_endpoints`) to form a coherent wall network.  
4. **Build wall footprints** (`build_wall_footprints`) and **extrude walls** (`extrude_walls`).  
5. **Resolve door positions** (`resolve_door_positions`) and **cut openings** (`cut_openings`).  
6. **Trace rooms** (`trace_rooms`) to define room boundaries.  
7. **Build floor slabs** (`build_floor_slabs`) to finalize the plan.  
8. **Publish** the complete model (`publish`) only when all artifacts are confirmed.  

## Verification  
- Confirm that `floor_slabs`, `walls_with_openings`, `door_positions`, and `room_boundaries` are present in the inventory.  
- Ensure all steps were executed in order without missing or repeating operations.  

## Constraints / Guardrails  
- Calibration must precede wall construction.  
- Door positions must be resolved before cutting openings.  
- Floor slabs must be built after room boundaries are defined.  
- Single-use processing: No step may be repeated or omitted.  

## Output  
A complete floor plan deliverable (`complete_model`) validated through publication.
