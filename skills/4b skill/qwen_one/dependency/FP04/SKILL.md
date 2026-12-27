

### Skill: Sequential Processing for Floor-Plan Deliverables  
**Rules and Applicability:**  
1. **Extract Wall Axes First**: `extract_wall_axes` must precede `split_intersections` and `weld_endpoints` to define structural boundaries.  
   - **Counterexample**: R02 skipped `extract_wall_axes` but failed to generate `walls_with_openings`.  
   - **Trajectory**: R01, R03, R05, R10, R14, R19.  

2. **Split Intersections and Weld Endpoints**: `split_intersections` → `weld_endpoints` ensures accurate wall network alignment.  
   - **Counterexample**: R06 skipped `split_intersections` and failed to publish.  
   - **Trajectory**: R01, R03, R05, R10, R14, R19.  

3. **Trace Rooms for Floor/Door Logic**: `trace_rooms` is critical for generating `floor_slabs` or locating `door_positions`.  
   - **Counterexample**: R04 skipped `trace_rooms` and failed to publish `complete_model`.  
   - **Trajectory**: R01, R03, R10, R14, R19.  

4. **Resolve Door Positions Before Cutting Openings**: `resolve_door_positions` → `cut_openings` ensures openings align with door schedules.  
   - **Counterexample**: R04 skipped `resolve_door_positions` and failed to publish.  
   - **Trajectory**: R01, R05, R10, R14, R19.  

5. **Conditional Steps Based on Starting Stock**:  
   - If `metric_mosaic` is in starting stock (e.g., R03, R11), skip `calibrate_mosaic`.  
   - If `wall_network` is present (e.g., R10, R14), skip `split_intersections` if redundant.  

**Unresolved Cases**:  
- **R02**: `build_wall_footprints` and `extrude_walls` were performed, but `walls_with_openings` failed. Possible missing step: `cut_openings` after `resolve_door_positions`.  
- **R06**: `build_wall_footprints` failed due to missing `split_intersections` or `weld_endpoints`.  

**Publication Requirements**:  
- **`door_positions`**: Must include `trace_rooms` → `resolve_door_positions` → `publish`.  
- **`floor_slabs`**: Requires `trace_rooms` → `build_floor_slabs` → `publish`.  
- **`walls_with_openings`**: Needs `resolve_door_positions` → `cut_openings` → `publish`.  
- **`complete_model`**: Depends on `cut_openings` and `build_floor_slabs` in sequence.  

**Key Insight**:  
Success hinges on sequential processing of structural (axes, walls) and spatial (rooms, doors) logic, with conditional steps optimized by starting stock. Skipping critical intermediates (e.g., `split_intersections`) or misordering (e.g., `cut_openings` before `resolve_door_positions`) leads to publication failures.