

### Reusable Skill for Floor-Plan Tasks

#### **Supported Rules**
1. **Door Position Table (door_positions)**  
   - **Required Output**: `door_positions`  
   - **Steps**:  
     - Calibrate east/west sheets (if missing).  
     - Stitch sheets to create `assembled_plan`.  
     - Extract wall axes → Split intersections → Weld endpoints to form `wall_network`.  
     - Resolve door positions using `resolve_door_positions`.  
     - **Publish** only when `door_positions` is confirmed.  
   - **Trajectory Examples**: R01, R07 (successful); R03, R07 (failed due to missing `door_positions`).

2. **Room Floors (floor_slabs)**  
   - **Required Output**: `floor_slabs`  
   - **Steps**:  
     - Stitch sheets → Extract axes → Split intersections → Weld endpoints.  
     - Trace rooms to get `room_boundaries`.  
     - Build floor slabs using `build_floor_slabs`.  
     - **Publish** only when `floor_slabs` is confirmed.  
   - **Trajectory Examples**: R02, R12 (successful); R06, R15 (failed due to missing `room_boundaries`).

3. **Wall Model (walls_with_openings)**  
   - **Required Output**: `walls_with_openings`  
   - **Steps**:  
     - Build wall footprints → Extrude walls to get `wall_solids`.  
     - Resolve door positions → Cut openings using `cut_openings`.  
     - **Publish** only when `walls_with_openings` is confirmed.  
   - **Trajectory Examples**: R05, R14, R18 (successful); R03, R04 (failed due to missing `walls_with_openings`).

4. **Complete Model (complete_model)**  
   - **Required Output**: Both `walls_with_openings` and `floor_slabs`  
   - **Steps**:  
     - Combine workflows for **walls_with_openings** and **floor_slabs**.  
     - **Publish** only when both outputs are confirmed.  
   - **Trajectory Examples**: R09, R10 (successful); R08, R19 (failed due to missing `floor_slabs` or `walls_with_openings`).

---

#### **Unresolved Cases**
- **Order of Operations**: Some workflows (e.g., R09) interleave wall and floor steps, while others (e.g., R02) separate them. No strict ordering is enforced as long as required outputs are present.  
- **Missing Prerequisites**: If `assembled_plan` or `wall_network` is missing, steps like `trace_rooms` or `resolve_door_positions` fail silently. Ensure `stitch_sheets` is called early if `assembled_plan` is not in starting stock.  

#### **Counterexamples**
- **R03**: Published `walls_with_openings` without `floor_slabs` for `complete_model` → rejected.  
- **R04**: Published `walls_with_openings` without completing wall steps → rejected.  
- **R16**: Successfully published `door_positions` without `floor_slabs` (task-specific requirement).  

---

#### **Rule Summary**
Always verify the **required_output** for the task and ensure all dependent steps are completed. Use `inspect` to confirm inventory before publishing. Avoid redundant steps (e.g., reusing `assembled_plan` from starting stock).