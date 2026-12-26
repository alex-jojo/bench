---
name: floor-plan-model-assembly-composition
description: |
  High-level orchestration of floor-plan model construction through sequential execution of wall network creation, extrusion, door positioning, room boundary identification, and floor slab generation.
---

# Floor-Plan Model Assembly Composition  

## Purpose  
Define the abstract composition pattern for assembling complete floor-plan models by integrating lower-level operations: wall network construction, wall extrusion, door positioning, room boundary tracing, and floor slab generation, while enforcing dependency on calibrated geometry and sequential processing constraints.  

## When to Use  
When constructing a floor-plan model requiring interconnected walls, scheduled door openings, room-specific floor slabs, and explicit dependency on calibrated geometry.  

## Inputs / Expected Context  
- `assembled_plan` (from starting_stock)  
- `metric_mosaic` (from starting_stock or calibrate_mosaic)  

## Workflow  
1. [reuse skill: wall-axis-network-construction | when: wall network required | provides: connected wall topology]  
2. [reuse skill: floor-plan-model-assembly-pipeline | when: model assembly needed | provides: complete floor-plan model]  
   - a. Construct wall footprints using `build_wall_footprints`  
   - b. Extrude walls to full height using `extrude_walls`  
   - c. Resolve door positions using `resolve_door_positions`  
   - d. Cut openings in wall solids using `cut_openings`  
   - e. Identify room boundaries using `trace_rooms`  
   - f. Build floor slabs using `build_floor_slabs`  
   - g. Export final model using `publish` (requires `floor_slabs` and `walls_with_openings` in inventory)  

## Verification  
Confirm `floor_slabs` and `walls_with_openings` are present in inventory before executing `publish`.  

## Constraints / Guardrails  
- Single-use processing: No step may be repeated once completed.  
- Requires valid `assembled_plan` with calibrated geometry.  
- `metric_mosaic` must be available for wall-axis-network-construction.  
- `publish` is blocked until all required artifacts are confirmed.  

## Output  
A complete floor-plan model containing `floor_slabs` and `walls_with_openings`, orchestrated through sequential reuse of lower-level skills.
