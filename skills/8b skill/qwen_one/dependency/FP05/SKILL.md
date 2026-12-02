

### Reusable Skill: Floor-Plan Construction Workflow

**Supported Rules and Applicability:**
1. **Calibration and Assembly**  
   - **Rule**: If `east_metric` or `west_metric` are not in the starting stock, calibrate the respective sheet first.  
   - **Applicability**: Required for all trajectories involving `assembled_plan` (e.g., R01, R06, R14).  
   - **Unresolved**: Trajectories like R05 failed due to missing calibration steps, but the tool `calibrate_east_sheet` is explicitly called in R05, suggesting calibration is always needed if the metric is not pre-present.

2. **Wall Network Construction**  
   - **Rule**: After stitching sheets, extract wall axes, split intersections, and weld endpoints to form `wall_network`.  
   - **Applicability**: Critical for all wall-related tasks (R03, R06, R14).  
   - **Counterexample**: R03 failed to extrude walls before cutting openings, leading to rejection. This highlights the dependency on `wall_solids` for `cut_openings`.

3. **Wall and Door Processing**  
   - **Rule**: Build wall footprints, extrude to `wall_solids`, resolve door positions, and cut openings.  
   - **Applicability**: Mandatory for `walls_with_openings` (R06, R14, R20).  
   - **Unresolved**: R03 skipped `extrude_walls` directly, causing failure. The skill must enforce this sequence.

4. **Room and Floor Slab Creation**  
   - **Rule**: Trace rooms, then build floor slabs using `room_boundaries`.  
   - **Applicability**: Required for `floor_slabs` (R02, R12).  
   - **Counterexample**: R07 failed to trace rooms before building slabs, leading to rejection. This step is optional for wall-only tasks.

5. **Publication Condition**  
   - **Rule**: Publish only when all required outputs (e.g., `door_positions`, `walls_with_openings`, `floor_slabs`) are present.  
   - **Applicability**: All successful trajectories (R01, R06, R09) validate this.  
   - **Unresolved**: R05 and R04 failed due to missing intermediate steps (e.g., `door_positions` not resolved before publication).

**Unresolved Cases:**  
- **Dependency on Starting Stock**: Some trajectories (e.g., R02) include pre-calibrated metrics, while others (R05) require explicit calibration. The skill must dynamically check for existing outputs.  
- **Order of Operations**: Conflicting steps (e.g., `trace_rooms` vs. `build_floor_slabs`) may require context-specific ordering, but the core sequence remains consistent.  

**Skill Summary:**  
This skill ensures a robust workflow for floor-plan tasks by prioritizing calibration, wall network construction, and sequential processing of walls and doors. It adapts to missing inputs but requires strict adherence to the order of operations to avoid failures.