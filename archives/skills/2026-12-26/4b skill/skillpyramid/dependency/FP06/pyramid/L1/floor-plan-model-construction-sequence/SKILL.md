---
name: floor-plan-model-construction-sequence
description: |
  High-level framework for sequential floor-plan model development through irreversible processing steps.
---

# Floor-Plan Model Construction Sequence  

## Purpose  
A structured workflow for building architectural floor plans via sequential, single-use processing of wall networks, openings, room boundaries, and final calibration.  

## When to Use  
When constructing floor plans requiring wall network establishment, door/opening placement, room boundary tracing, and final model validation.  

## Inputs / Expected Context  
- Starting stock: `assembled_plan`, `metric_mosaic`, `wall_axes`, `split_axes`  
- Required outputs: `floor_slabs`, `walls_with_openings`, `room_boundaries`, `complete_model`  

## Workflow  
1. **Wall Network Foundation**:  
   - `weld_endpoints` → `split_intersections` → `wall_network`  
2. **Wall Structure Generation**:  
   - `build_wall_footprints` → `extrude_walls` → `wall_solids`  
3. **Opening Coordination**:  
   - `resolve_door_positions` → `cut_openings` → `walls_with_openings`  
4. **Room Boundary Definition**:  
   - `trace_rooms` → `room_boundaries`  
5. **Floor Slab Assembly**:  
   - `build_floor_slabs` → `floor_slabs`  
6. **Final Calibration**:  
   - `stitch_sheets` → `calibrate_mosaic` → `metric_mosaic`  
7. **Model Validation**:  
   - `publish` (only after all artifacts are confirmed in `available_outputs`)  

## Verification  
- All intermediate outputs (`wall_network`, `wall_solids`, `door_positions`, `room_boundaries`, `floor_slabs`) must be present in `available_outputs`.  
- `publish` must succeed only after `complete_model` (via `metric_mosaic` and `assembled_plan`) is validated.  

## Constraints / Guardrails  
- Tools must be applied in strict sequence; reusing completed operations voids the candidate.  
- `publish` is irreversible and ends the order immediately.  
- Missing outputs (e.g., `floor_slabs`, `walls_with_openings`) result in submission rejection.  

## Output  
A validated floor-plan model (`complete_model`) containing:  
- Wall structures with openings  
- Room boundaries  
- Floor slabs  
- Calibrated metric alignment  
- Final publication-ready artifacts
