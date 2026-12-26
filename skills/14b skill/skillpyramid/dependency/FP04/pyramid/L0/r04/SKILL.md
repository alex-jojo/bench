---
name: dependency-fp04-r04
description: |
  Provisional Skill: Floor Plan Completion Dependencies
---

### Provisional Skill: Floor Plan Completion Dependencies

**Supported Rules**  
- To deliver `complete_model` (room floors + walls with openings), **both `floor_slabs` and `walls_with_openings`** must be present in the confirmed inventory at submission.  
- `walls_with_openings` requires prior completion of `wall_solids` (via `extrude_walls`) and `door_positions` (via `resolve_door_positions`).  
- `floor_slabs` is explicitly missing from the starting_stock and was never generated in this trajectory, explaining the rejected publication.  

**Applicability**  
- This rule applies to work orders targeting `complete_model` where `floor_slabs` is not pre-supplied. The trajectory confirms that omitting `floor_slabs` prevents successful submission, even if `walls_with_openings` is present.  

**Unresolved Cases**  
- **Untested possibility**: Could `floor_slabs` be derived from `wall_footprints` or `room_boundaries` without explicit `build_floor_slabs` processing? (No evidence in this trajectory.)  
- **Evidence rules out**: The assumption that `metric_mosaic` or `assembled_plan` alone suffice for `complete_model`.  

**Cited Trajectory**  
- **R04**: Submission failed despite `walls_with_openings` being present, due to absence of `floor_slabs` in the inventory.  

**Alternative Explanations**  
- If `build_floor_slabs` were a required but unlisted operation in starting_stock, its omission would invalidate the deliverable. This case highlights the necessity of explicitly verifying all required outputs against the inventory before submission.
