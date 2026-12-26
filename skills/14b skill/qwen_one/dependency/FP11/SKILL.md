

### Reusable Skill: Floor-Plan Processing Workflow

**Supported Rules:**
1. **Assemble Drawing Fragments**  
   - *When:* Starting stock includes `east_metric`/`west_metric` or `source_sheets`.  
   - *Do:*  
     `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints`.  
   - *Purpose:* Create a unified `assembled_plan` and `wall_network` for downstream operations.  

2. **Trace Rooms and Build Floor Slabs**  
   - *When:* Required output is `floor_slabs` or `complete_model`.  
   - *Do:*  
     `trace_rooms` (requires `wall_network`) → `build_floor_slabs`.  
   - *Purpose:* Generate `room_boundaries` and `floor_slabs` for room flooring.  

3. **Prepare Walls with Openings**  
   - *When:* Required output is `walls_with_openings` or `complete_model`.  
   - *Do:*  
     `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` (requires `room_boundaries`) → `cut_openings`.  
   - *Purpose:* Create `walls_with_openings` for door-cut walls.  

4. **Publish When All Artifacts Are Ready**  
   - *When:* Required output is met (e.g., `floor_slabs`, `walls_with_openings`, `complete_model`).  
   - *Check:*  
     - `floor_slabs`: Confirm `floor_slabs` in `available_outputs`.  
     - `walls_with_openings`: Confirm `walls_with_openings` in `available_outputs`.  
     - `complete_model`: Confirm both `floor_slabs` and `walls_with_openings`.  
   - *Do:* Use `publish` only when all required artifacts are confirmed.  

**Unresolved Cases:**  
- **Order of `trace_rooms` vs. `build_floor_slabs`:** In R01 and R13, `trace_rooms` precedes `build_floor_slabs`, but in R04, an attempt to build floor slabs before tracing rooms failed (step 4). This suggests `trace_rooms` is a strict prerequisite for `build_floor_slabs`.  
- **`resolve_door_positions` Dependency:** In R02 and R09, `resolve_door_positions` was omitted before `publish`, leading to rejection. This confirms `resolve_door_positions` is required for `complete_model` and `walls_with_openings`.  

**Counterexamples:**  
- **R04:** Published without `walls_with_openings` (failed).  
- **R02:** Published without `walls_with_openings` (failed).  
- **R06/R07:** Published without `room_boundaries` (failed).  

**Key Takeaway:**  
Always validate required outputs against `available_outputs` before publishing. For `complete_model`, ensure both `floor_slabs` and `walls_with_openings` are present. For `door_positions`, ensure `room_boundaries` are generated via `trace_rooms`.