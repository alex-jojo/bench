---
name: dependency-fp04-r10
description: |
  Skill: Sequential Processing for Complete Model Assembly
---

### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Weld Endpoints First:** `weld_endpoints` must precede wall-related operations (e.g., `extrude_walls`, `cut_openings`) to form a coherent wall network (`wall_network`).  
   - *Observation (R10, Step 1):* `wall_network` is generated before `wall_solids`, ensuring walls are connected.  
   - *Untested Possibility:* Could `wall_network` be created later? No, as `wall_solids` depends on it.  

2. **Wall Footprints and Extrusion:** `build_wall_footprints` → `extrude_walls` is required to produce `wall_solids`.  
   - *Observation (R10, Steps 2–3):* `wall_footprints` is created before `wall_solids`, aligning with geometric dependencies.  
   - *Evidence Rules Out:* Skipping `build_wall_footprints` would fail to generate `wall_solids`.  

3. **Room Boundaries and Floor Slabs:** `trace_rooms` must occur before `build_floor_slabs` to define room boundaries.  
   - *Observation (R10, Steps 4–5):* `room_boundaries` is available before `floor_slabs`, ensuring floors align with rooms.  
   - *Alternative Explanation:* Could floors be built without room boundaries? Possibly, but this sequence ensures accuracy.  

4. **Door Openings Dependency:** `resolve_door_positions` → `cut_openings` is critical for openings.  
   - *Observation (R10, Steps 6–7):* `door_positions` is generated before `walls_with_openings`, validating positional data.  
   - *Untested Possibility:* Could openings be cut without resolving positions? No, as `door_positions` is a prerequisite.  

**Unresolved Cases:**  
- **Order Flexibility:** Could `split_intersections` or `calibrate_*` tools be inserted earlier? The trajectory does not include them, but their absence does not invalidate the sequence.  
- **Parallel Processing:** Could some steps (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`) be interleaved? The recorded order does not require it, but the rules do not prohibit it.  

**Applicability:** This sequence works for the given instance (FP04) but may vary based on starting_stock or target deliverables. Always verify prerequisite outputs before processing.
