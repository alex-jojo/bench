---
name: dependency-fp02-r17
description: |
  Provisional Skill: Floor-Plan Completion Workflow
---

### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rules**:  
1. **Sequential Dependencies**:  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`  
   - Each step produces an output required for the subsequent operation (e.g., `wall_solids` from `extrude_walls` is needed for `cut_openings`).  
   - The final `publish` requires all outputs listed in `starting_stock` plus `floor_slabs` and `walls_with_openings`.  

2. **Inventory Management**:  
   - Reuse pre-existing outputs (e.g., `assembled_plan`, `door_positions`, `metric_mosaic`) from `starting_stock` to avoid redundant processing.  
   - Validate inventory completeness before `publish` via `inspect` (implied by the terminal `process_score` of 1.0).  

**Applicability**:  
This workflow applies to tasks requiring a complete model with walls, floors, and door openings, given pre-existing fragments like `assembled_plan` and `door_positions`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `trace_rooms` or `split_intersections` be interleaved? The evidence does not test this, but the observed success suggests strict sequentiality.  
- **Missing Prerequisites**: If `wall_solids` were absent, `cut_openings` would fail (evidenced by the trajectory’s success relying on `wall_solids` being present).  

**Cited Trajectory**: R17 (FP02) demonstrates the workflow’s validity, with all steps contributing to the `complete_model` target. The terminal `task_success` confirms the sequence’s efficacy under the given conditions.
