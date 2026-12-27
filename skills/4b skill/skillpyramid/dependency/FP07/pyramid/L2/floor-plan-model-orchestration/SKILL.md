---
name: floor-plan-model-orchestration
description: |
  High-level coordination of architectural model assembly, validation, and publication
---

# Floor-Plan Model Orchestration  

## Purpose  
Systematically assemble, validate, and publish architectural floor-plan models by sequencing spatial data processing, wall/room coordination, and final output verification.  

## When to Use  
When constructing complete architectural models requiring:  
- Plan assembly from fragments  
- Wall/room spatial relationships  
- Door/opening resolution  
- Final publication validation  

## Inputs / Expected Context  
- Starting stock: assembled_plan, wall_axes, split_axes, wall_network  
- Pre-existing outputs: room_boundaries, wall_solids, door_positions  
- Required tools: stitch_sheets, weld_endpoints, trace_rooms, resolve_door_positions, cut_openings  

## Workflow  
1. **Assemble Fragments**  
   - Stitch individual sheets into a unified plan (`stitch_sheets`)  
   - Calibrate fragments for metric alignment (`calibrate_east_sheet`, `calibrate_west_sheet`)  

2. **Process Wall Structure**  
   - Extract wall axes and split intersections (`extract_wall_axes`, `split_intersections`)  
   - Weld endpoints into continuous wall networks (`weld_endpoints`)  
   - Build wall footprints and extrude walls (`build_wall_footprints`, `extrude_walls`)  

3. **Define Spatial Relationships**  
   - Trace room boundaries from wall networks (`trace_rooms`)  
   - Resolve scheduled door openings in model coordinates (`resolve_door_positions`)  

4. **Finalize Model**  
   - Cut openings in wall solids (`cut_openings`)  
   - Build floor slabs from room boundaries (`build_floor_slabs`)  
   - Validate all components for publication (`publish`)  

## Verification  
- Confirm `complete_model` is in `available_outputs` with all required artifacts:  
  - `walls_with_openings`  
  - `floor_slabs`  
  - `assembled_plan`  
  - `door_positions`  

## Constraints / Guardrails  
- **Sequential Dependencies**: Wall axes → wall network → room boundaries → floor slabs  
- **Single-Use Processing**: No repeated operations (e.g., `split_intersections` is irreversible)  
- **Publication Requirements**: All artifacts must be in confirmed inventory for `publish`  
- **Spatial Validity**: Missing door positions or unprocessed walls void the candidate  

## Output  
complete_model (validated architectural floor-plan with spatially accurate walls, rooms, and openings)
