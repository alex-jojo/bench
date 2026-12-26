---
name: dependency-fp10-r20
description: |
  Provisional Skill: Floor-Plan Completion Sequence
---

### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rule:** To deliver a complete floor-plan model, perform operations in the following order:  
1. **Build floor slabs** (`build_floor_slabs`) to generate `floor_slabs`.  
2. **Build wall footprints** (`build_wall_footprints`) to produce `wall_footprints`.  
3. **Extrude walls** (`extrude_walls`) to create `wall_solids` from footprints.  
4. **Cut openings** (`cut_openings`) using `door_positions` to form `walls_with_openings`.  
5. **Publish** (`publish`) only after all artifacts (`assembled_plan`, `metric_mosaic`, `room_boundaries`, `walls_with_openings`, `floor_slabs`) are confirmed.  

**Applicability:** This sequence works when starting_stock includes `assembled_plan`, `door_positions`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`.  

**Unresolved Cases:**  
- **Alternative Order:** If `extrude_walls` is skipped, `wall_solids` (required for `cut_openings`) would be missing, invalidating the model.  
- **Untested Possibility:** Could `cut_openings` be performed before `extrude_walls`? The evidence rules this out, as `wall_solids` is a prerequisite for openings.  

**Observation Cite:** Trajectory R20 (FP10) shows all steps succeed in sequence, with `publish` accepted as the final action. This does not establish an "always" rule but confirms the sequence works in this context.
