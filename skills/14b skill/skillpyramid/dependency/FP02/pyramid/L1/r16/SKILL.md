---
name: dependency-fp02-r16
description: |
  Provisional Skill: **Build Floor Slabs for Complete Model Delivery**
---

# Provisional Skill: **Build Floor Slabs for Complete Model Delivery**

## Purpose  
Ensure floor_slabs are generated to complete the model deliverable, leveraging pre-existing wall-opening generation capabilities.

## When to Use  
When `assembled_plan` and `metric_mosaic` are available but `floor_slabs` are missing, and wall-related operations like `walls_with_openings` and `room_boundaries` have been completed.

## Inputs / Expected Context  
- `assembled_plan` (from `stitch_sheets`)  
- `metric_mosaic` (from `calibrate_mosaic`)  
- `walls_with_openings` (via `generate-walls-with-openings`)  
- `room_boundaries` (from `trace_rooms`)  

## Workflow  
1. [reuse skill: generate-walls-with-openings | when: walls_with_openings needed | provides: walls_with_openings]  
2. Execute `build_floor_slabs` to generate `floor_slabs` from `assembled_plan` and `room_boundaries`.  
3. Confirm `floor_slabs` is in inventory before attempting publication.  

## Verification  
Check that `floor_slabs` is available and `complete_model` can be published with both `walls_with_openings` and `floor_slabs`.  

## Constraints / Guardrails  
- `generate-walls-with-openings` must complete successfully before `build_floor_slabs` is executed.  
- `floor_slabs` cannot be regenerated if already attempted; reusing `build_floor_slabs` with missing inputs voids the candidate.  

## Output  
`floor_slabs` (room floor slabs for complete model delivery).
