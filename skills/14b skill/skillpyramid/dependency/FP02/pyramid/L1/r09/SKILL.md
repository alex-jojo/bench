---
name: dependency-fp02-r09
description: |
  Floor-Plan Model Assembly Workflow with Shared Wall-Opening Fabrication
---

# Floor-Plan Model Assembly Workflow

## Purpose  
Assemble a complete floor-plan model by integrating wall-opening fabrication, room boundary tracing, and floor slab generation, leveraging the shared `generate-walls-with-openings` atomic operation.

## When to Use  
When assembling a floor-plan model requiring walls_with_openings, room_boundaries, and floor_slabs, with pre-existing `assembled_plan` and `metric_mosaic` in inventory.

## Inputs / Expected Context  
- `assembled_plan` (from `stitch_sheets`)  
- `metric_mosaic` (from `calibrate_mosaic`)  
- `wall_footprints` (from `build_wall_footprints`)  

## Workflow  
1. **[reuse skill: generate-walls-with-openings | when: wall_footprints available | provides: walls_with_openings]**  
2. Run `trace_rooms` using `walls_with_openings` to generate `room_boundaries`.  
3. Execute `build_floor_slabs` with `room_boundaries` as input to produce `floor_slabs`.  
4. Validate `publish` prerequisites: `floor_slabs`, `walls_with_openings`, `assembled_plan`, and `metric_mosaic` must all be confirmed in inventory.  

## Verification  
- Confirm `walls_with_openings` is generated via the shared operation.  
- Ensure `room_boundaries` and `floor_slabs` are present before submission.  
- Verify `assembled_plan` and `metric_mosaic` are pre-existing in inventory.  

## Constraints / Guardrails  
- `generate-walls-with-openings` must complete before `trace_rooms` (room boundaries depend on wall geometry).  
- `build_floor_slabs` cannot proceed without `room_boundaries`.  
- `publish` is blocked if any required inventory item is missing.  

## Output  
`complete_model` (validated floor-plan model with walls, rooms, and slabs).
