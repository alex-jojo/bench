---
name: floor-plan-model-assembly-pipeline
description: |
  Abstract skill representing the canonical workflow for assembling floor-plan models from calibrated geometry.
---

# Floor-Plan Model Assembly Pipeline  

## Purpose  
Define the high-level composition pattern for generating complete floor-plan models, encompassing wall networks, door openings, room boundaries, and floor slabs.  

## When to Use  
When constructing a complete floor-plan model requiring interconnected walls, scheduled door openings, and room-specific floor slabs.  

## Inputs / Expected Context  
- `assembled_plan` (from starting_stock)  
- `metric_mosaic` (from starting_stock or calibrate_mosaic)  
- Optionally: `wall_network` (from wall-axis-network-construction)  

## Workflow  
1. [reuse skill: wall-axis-network-construction | when: wall network needed | provides: connected wall topology]  
2. Construct wall footprints using `build_wall_footprints`  
3. Extrude walls to full height using `extrude_walls`  
4. Resolve door positions using `resolve_door_positions`  
5. Cut openings in wall solids using `cut_openings`  
6. Identify room boundaries using `trace_rooms`  
7. Build floor slabs using `build_floor_slabs`  
8. Export final model using `publish` (requires `floor_slabs` and `walls_with_openings` in inventory)  

## Verification  
Confirm `floor_slabs` and `walls_with_openings` are present in inventory before executing `publish`.  

## Constraints / Guardrails  
- Single-use processing: No step may be repeated once completed.  
- Requires valid `assembled_plan` with calibrated geometry.  
- `metric_mosaic` must be available for wall-axis-network-construction.  
- `publish` is blocked until all required artifacts are confirmed.  

## Output  
A complete floor-plan model containing `floor_slabs` and `walls_with_openings`.
