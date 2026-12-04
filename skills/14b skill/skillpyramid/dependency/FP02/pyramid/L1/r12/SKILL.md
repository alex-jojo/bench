---
name: dependency-fp02-r12
description: |
  Provisional Skill: Floor-Plan Assembly Workflow
---

### Provisional Skill: Floor-Plan Assembly Workflow

**Supported Rules**  
1. **Wall Assembly Sequence**:  
   - [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network and door_positions available | provides: walls_with_openings] is required to generate `walls_with_openings`.  
   - *Observation*: Trajectory R12 successfully used this sequence (Steps 1–4) to produce walls_with_openings, which was critical for the deliverable.  

2. **Floor Slab Dependency**:  
   - `trace_rooms` must precede `build_floor_slabs` to define room boundaries.  
   - *Observation*: Step 5 (`trace_rooms`) generated `room_boundaries`, which was prerequisite for Step 6 (`build_floor_slabs`).  

3. **Submission Triggers**:  
   - `publish` is valid only when `floor_slabs` and `walls_with_openings` are confirmed (along with other intermediate outputs).  
   - *Observation*: Step 7 (`publish`) succeeded after all required artifacts (including floor_slabs and walls_with_openings) were in the inventory.  

**Applicability**  
- This workflow applies to instances where the starting_stock includes `wall_network` and `split_axes` (as in R12).  
- Assumes no need to recalibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitch sheets (`stitch_sheets`), as these were already present in starting_stock.  

**Unresolved Cases**  
- **Untested Possibilities**:  
  - Could `extrude_walls` be skipped if `wall_solids` were already in starting_stock?  
  - Might `resolve_door_positions` be reordered relative to `cut_openings`?  
- **Ruled Out by Evidence**:  
  - Repeating operations (e.g., re-running `build_wall_footprints`) is invalid, as confirmed by the "single-use processing" rule.  
  - Directly publishing without `floor_slabs` or `walls_with_openings` would fail (per R12’s terminal outcome).  

**Citations**  
- Trajectory R12 Steps 1–7, observations confirming sequential processing and submission validity.
