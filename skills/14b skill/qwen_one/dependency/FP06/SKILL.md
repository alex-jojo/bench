

### Reusable Skill: Floor-Plan Model Assembly

**Rules and Dependencies:**

1. **Wall Network Construction**  
   - **Required Steps**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls`  
   - **Purpose**: Generate a coherent wall network (`wall_network`) and extruded wall solids (`wall_solids`).  
   - **Prerequisite**: `assembled_plan` (provided in starting_stock).  

2. **Door Positioning**  
   - **Required Step**: `resolve_door_positions`  
   - **Prerequisite**: `wall_network` (from wall network construction).  
   - **Output**: `door_positions` (required for "door-position table" deliverables).  

3. **Wall Openings**  
   - **Required Step**: `cut_openings`  
   - **Prerequisite**: `wall_solids` (from wall network construction) and `door_positions` (from door positioning).  
   - **Output**: `walls_with_openings` (required for "wall model" deliverables).  

4. **Room Boundaries and Floor Slabs**  
   - **Required Steps**: `trace_rooms` → `build_floor_slabs`  
   - **Prerequisite**: `wall_network` (from wall network construction).  
   - **Output**: `room_boundaries` and `floor_slabs` (required for "room floors" or "complete_model" deliverables).  

5. **Publication Requirements**  
   - **Door-Position Table**: Submit when `door_positions` is available.  
   - **Wall Model**: Submit when `walls_with_openings` is available.  
   - **Room Floors**: Submit when `floor_slabs` is available.  
   - **Complete Model**: Submit when **both** `walls_with_openings` and `floor_slabs` are available.  

---

**Applicability and Observations:**  
- **Success Cases**: Trajectories like **R01** (door positions), **R02** (floor slabs), **R05** (complete model), and **R20** (complete model) followed the above sequence, ensuring all required outputs were generated before submission.  
- **Failure Cases**:  
  - **R03** failed because `trace_rooms` and `build_floor_slabs` were skipped for a "complete_model" task, leaving `floor_slabs` missing.  
  - **R04** failed due to missing `floor_slabs` for a "wall model" task (though not strictly required, the task might have implied completeness).  
  - **R06–R07** failed by skipping `build_wall_footprints` or `extrude_walls`, preventing `wall_solids` for `cut_openings`.  

**Unresolved Alternatives:**  
- **Order Flexibility**: Some steps (e.g., `trace_rooms` vs. `cut_openings`) may be reordered if dependencies are met, but no evidence supports this.  
- **Redundant Steps**: Trajectories like **R08** included `stitch_sheets` and `calibrate_mosaic` even when `assembled_plan` was already present, suggesting potential redundancy.  

**Action Plan:**  
For any work order:  
1. Construct wall network (steps 1–4).  
2. Resolve door positions (step 2) **if** deliverable requires `door_positions`.  
3. Cut openings (step 3) **if** deliverable requires `walls_with_openings`.  
4. Trace rooms and build floor slabs (steps 4–5) **if** deliverable requires `floor_slabs`.  
5. Submit only when all required outputs are confirmed in `available_outputs`.  

**Counterexamples to Avoid:**  
- Submitting before `walls_with_openings` or `floor_slabs` are complete (e.g., **R03**, **R04**).  
- Skipping wall network steps (e.g., **R08**, **R15**).