

### Reusable Skill: Floor-Plan Processing Dependencies

**Rule 1: Door Position Table (door_positions)**  
- **Required Steps**:  
  1. Calibrate fragments (east/west) if missing.  
  2. Stitch sheets → `assembled_plan`.  
  3. Extract wall axes → `wall_axes`.  
  4. Split intersections → `split_axes`.  
  5. Weld endpoints → `wall_network`.  
  6. Resolve door positions → `door_positions`.  
- **Submission**: Publish only when `door_positions` is confirmed.  

**Rule 2: Room Floor Slabs (floor_slabs)**  
- **Required Steps**:  
  1. Calibrate fragments (east/west) if missing.  
  2. Stitch sheets → `assembled_plan`.  
  3. Extract wall axes → `wall_axes`.  
  4. Split intersections → `split_axes`.  
  5. Weld endpoints → `wall_network`.  
  6. Trace rooms → `room_boundaries`.  
  7. Build floor slabs → `floor_slabs`.  
- **Submission**: Publish only when `floor_slabs` is confirmed.  

**Rule 3: Wall Model with Openings (walls_with_openings)**  
- **Required Steps**:  
  1. Calibrate fragments (east/west) if missing.  
  2. Stitch sheets → `assembled_plan`.  
  3. Extract wall axes → `wall_axes`.  
  4. Split intersections → `split_axes`.  
  5. Weld endpoints → `wall_network`.  
  6. Build wall footprints → `wall_footprints`.  
  7. Extrude walls → `wall_solids`.  
  8. Resolve door positions → `door_positions`.  
  9. Cut openings → `walls_with_openings`.  
- **Submission**: Publish only when `walls_with_openings` is confirmed.  

**Rule 4: Complete Floor-Plan Model (complete_model)**  
- **Required Steps**:  
  Combine dependencies from **Rule 2** (floor_slabs) and **Rule 3** (walls_with_openings).  
- **Submission**: Publish only when both `floor_slabs` and `walls_with_openings` are confirmed.  

**Counterexamples & Notes**:  
- **Failed Cases**:  
  - R03/R04/R08/R13/R15: Published prematurely without required outputs (e.g., missing `floor_slabs` or `walls_with_openings`).  
  - R10: Invalid action (build_wall_footprints) attempted without `wall_network` (weld_endpoints missing).  
- **Unresolved Alternatives**:  
  - `stitch_sheets` is optional if `assembled_plan` is already in starting_stock.  
  - `trace_rooms` and `build_floor_slabs` are only needed for `floor_slabs` deliverables.  

**Action Plan**:  
1. Use `inspect` to confirm starting_stock and identify missing prerequisites.  
2. Execute required steps in order, reusing existing outputs.  
3. Submit only when all required deliverables (e.g., `door_positions`, `floor_slabs`, `walls_with_openings`) are confirmed in available_outputs.