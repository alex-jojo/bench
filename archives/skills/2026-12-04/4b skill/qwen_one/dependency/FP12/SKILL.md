

**Skill: Sequential Processing for Floor-Plan Deliverables**  
**Rules:**  
1. **Door Positions (door_positions):**  
   - **Sequence:** `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` → `publish`.  
   - **Applicability:** Required when starting stock includes `assembled_plan` and `source_sheets`.  
   - **Counterexample:** If `calibrate_mosaic` is already in the inventory, skip it.  

2. **Floor Slabs (floor_slabs):**  
   - **Sequence:** `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`.  
   - **Applicability:** Required when starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`.  
   - **Counterexample:** If `trace_rooms` is already available, skip prior steps.  

3. **Walls with Openings (walls_with_openings):**  
   - **Sequence:** `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
   - **Applicability:** Required when starting stock includes `assembled_plan`, `metric_mosaic`, and `room_boundaries`.  
   - **Counterexample:** If `extrude_walls` is already in the inventory, skip it.  

4. **Complete Model (complete_model):**  
   - **Sequence:** `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
   - **Applicability:** Required when starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`.  
   - **Counterexample:** If `build_wall_footprints` is already available, skip it.  

**Unresolved Cases:**  
- **R06:** Failed due to missing `build_wall_footprints` (starting stock lacked `wall_network`).  
- **R07:** Failed to resolve doors before publishing (missing `trace_rooms`).  
- **R17:** Failed to cut openings after resolving doors (missing `cut_openings`).  

**Observations:**  
- **R01, R03, R15, R18, R19, R20** succeeded by strictly following the required sequence.  
- **R02, R07, R17** failed due to missing prerequisites (e.g., `trace_rooms`, `cut_openings`).  
- **R05, R13, R18** used `extrude_walls` directly for walls_with_openings, bypassing `build_wall_footprints`.  

**Conclusion:**  
The skill prioritizes the required output’s sequence, ensuring prerequisites (e.g., `trace_rooms`, `resolve_door_positions`) are completed before final steps. Starting stock determines skipped steps, but unresolved cases highlight the need for strict adherence to order.