

### Reusable Skill for Floor-Plan Tasks (Instance FP09)

**Rule 1: Assemble Plan First**  
- **When**: Starting stock lacks `assembled_plan`.  
- **Do**: Calibrate both east/west sheets (if missing), then stitch them.  
- **Observation**: Trajectories R01, R02, R05, R09, R16, R18, R19, R20 all calibrate and stitch sheets first when `assembled_plan` is missing.  
- **Counterexample**: R10 (failed) attempted to build wall footprints without assembling sheets, but this was invalid.

**Rule 2: Process Wall Geometry Before Door Positions**  
- **When**: Target requires `door_positions` or `walls_with_openings`.  
- **Do**:  
  1. Extract wall axes → split intersections → weld endpoints → resolve door positions.  
  2. For walls_with_openings: build wall footprints → extrude walls → cut openings.  
- **Observation**:  
  - Success: R01 (door positions), R05, R14, R16 (walls_with_openings).  
  - Failure: R03 (published without cutting openings), R04 (published without wall footprints).  

**Rule 3: Floor Slabs Require Room Boundaries**  
- **When**: Target is `floor_slabs`.  
- **Do**: Trace rooms after wall network is built (via split/weld steps).  
- **Observation**:  
  - Success: R02, R11, R20 (used `trace_rooms` → `build_floor_slabs`).  
  - Failure: R06, R13 (published without tracing rooms).  

**Rule 4: Submission Depends on Required Output**  
- **When**: All artifacts for the target are in inventory.  
- **Do**: Publish.  
- **Observation**:  
  - Success: R01 (door_positions), R02 (floor_slabs), R05, R09, R14, R16, R18, R20 (complete_model).  
  - Failure: R03, R04, R06, R07, R08, R10, R13, R15, R17, R19 (published prematurely).  

**Unresolved Cases**:  
- **`complete_model`**: Requires both `floor_slabs` and `walls_with_openings`. Trajectories R03, R08, R18 show this dependency, but R08 failed due to missing `walls_with_openings`.  
- **Order of `trace_rooms` vs. `build_floor_slabs`**: R02 and R20 executed `trace_rooms` before `build_floor_slabs`, but R15 (failed) did the reverse. No evidence to prioritize one order over the other.  

**Action Plan**:  
1. Check starting stock for `assembled_plan` (calibrate/stitch if missing).  
2. For door positions: Process wall geometry (split/weld) → resolve door positions.  
3. For floor slabs: Trace rooms → build floor slabs.  
4. For walls_with_openings: Build footprints → extrude → resolve doors → cut openings.  
5. Only submit when all required outputs are confirmed in inventory.