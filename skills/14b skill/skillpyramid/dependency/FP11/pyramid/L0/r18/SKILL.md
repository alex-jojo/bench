---
name: dependency-fp11-r18
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules & Applicability**  
1. **Floor Slab Construction**:  
   - *Observation*: `build_floor_slabs` succeeded when `room_boundaries` (from starting_stock) were available.  
   - *Dependency*: Requires `room_boundaries` to define spatial extents.  
   - *Applicability*: Valid for this case; untested if `room_boundaries` could be derived from other sources.  

2. **Wall Footprint to Solid Workflow**:  
   - *Observation*: `build_wall_footprints` → `extrude_walls` → `cut_openings` chain completed successfully.  
   - *Dependency*: `extrude_walls` requires `wall_footprints` (produced by `build_wall_footprints`).  
   - *Applicability*: Confirmed for this trajectory; alternative paths (e.g., using `wall_network` directly) remain untested.  

3. **Door Positioning & Opening Integration**:  
   - *Observation*: `resolve_door_positions` (requires `wall_solids`) → `cut_openings` (requires `door_positions`) was valid.  
   - *Dependency*: `cut_openings` depends on both `wall_solids` and `door_positions`.  
   - *Applicability*: Confirmed here; no evidence rules out reordering `resolve_door_positions` earlier if `wall_solids` were precomputed.  

4. **Publication Conditions**:  
   - *Observation*: `publish` succeeded only after `floor_slabs`, `walls_with_openings`, and all starting_stock artifacts were confirmed.  
   - *Dependency*: Final submission requires `complete_model` (implicit in `walls_with_openings` and `floor_slabs`).  
   - *Applicability*: Valid for this case; unresolved if partial outputs (e.g., `floor_slabs` alone) could suffice.  

**Untested Possibilities**  
- Whether `split_axes` or `trace_rooms` could replace `room_boundaries` for floor slab alignment.  
- If `calibrate_mosaic` (unused here) could substitute for `assembled_plan` in workflows requiring metric calibration.  

**Evidence-Ruled-Out Cases**  
- Repeating operations (e.g., `build_floor_slabs` again) would void the candidate, as confirmed by trajectory R18’s irreversible failure rules.  
- Submitting before `walls_with_openings` was completed (observed in step 5: submission at step 6 was valid only after all dependencies were met).  

**Trajectory Reference**  
- *ID*: R18  
- *Key Observations*: Steps 1–6 confirmed sequential dependencies; `process_score` incremented with each required operation.
