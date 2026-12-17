

### Skill: Floor-Plan Construction Workflow  
**Supported Rules and Applicability:**  
1. **Wall Network Formation**  
   - **Rule:** `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls`  
   - **Applicability:** Required for generating `wall_solids` and `walls_with_openings`.  
   - **Counterexample:** R06 failed due to missing `stitch_sheets` before `calibrate_mosaic`, highlighting dependency on initial sheet alignment.  

2. **Room and Door Integration**  
   - **Rule:** `trace_rooms` → `resolve_door_positions` → `cut_openings`  
   - **Applicability:** Mandatory for `walls_with_openings` and `complete_model`.  
   - **Unresolved Case:** R03 failed to publish due to missing `trace_rooms` before `cut_openings` (step 5).  

3. **Floor Slab Generation**  
   - **Rule:** `build_floor_slabs` after `trace_rooms`  
   - **Applicability:** Required for `floor_slabs` deliverables.  
   - **Counterexample:** R08 failed to publish without `build_floor_slabs` (step 4).  

4. **Publication Dependency**  
   - **Rule:** `publish` only if `required_output` is in `available_outputs`.  
   - **Applicability:** All trajectories.  
   - **Unresolved Case:** R07 failed due to premature `publish` without `resolve_door_positions`.  

**Unresolved Alternatives:**  
- **Variability in Starting Stock:** Trajectories like R06 (missing `assembled_plan`) require prior steps (e.g., `stitch_sheets`) not universally applicable.  
- **Order of `calibrate_mosaic` vs. `extract_wall_axes`:** R01 and R05 used `calibrate_mosaic` early, while R05 required it later, suggesting context-dependent placement.  

**Citations:**  
- **Success:** R01 (door positions), R05 (walls_with_openings), R10 (complete_model).  
- **Failure:** R03 (missing `trace_rooms`), R04 (premature `publish`), R06 (missing `stitch_sheets`).  

**Reusability:** This workflow ensures prerequisite outputs are generated in sequence, avoiding irreversible failures. Adjustments for unique starting stocks (e.g., `assembled_plan`) may be needed.