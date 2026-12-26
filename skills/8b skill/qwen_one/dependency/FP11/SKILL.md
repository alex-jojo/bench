

### Reusable Skill: Floor-Plan Processing Workflow

**Supported Rules and Applicability:**
1. **Sheet Calibration and Assembly**  
   - **Rule:** Calibrate both east and west sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitch them into an `assembled_plan` to align fragments.  
   - **Applicability:** Required for all tasks involving combined drawings (e.g., `R01`, `R03`, `R05`).  
   - **Counterexample:** Trajectory `R06` failed to calibrate west sheet initially, leading to incomplete assembly.  

2. **Wall Network Construction**  
   - **Rule:** Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a `wall_network`.  
   - **Applicability:** Critical for room tracing and wall extrusion (e.g., `R01`, `R05`, `R10`).  
   - **Counterexample:** Trajectory `R08` failed to weld endpoints, causing a candidate void.  

3. **Room Boundaries and Floor Slabs**  
   - **Rule:** Trace rooms (`trace_rooms`) to identify `room_boundaries`, then build floor slabs (`build_floor_slabs`).  
   - **Applicability:** Directly tied to delivering `floor_slabs` (e.g., `R01`, `R13`).  
   - **Counterexample:** Trajectory `R11` attempted to resolve door positions prematurely, skipping room tracing.  

4. **Wall and Door Processing**  
   - **Rule:** Build wall footprints (`build_wall_footprints`), extrude walls (`extrude_walls`), resolve door positions (`resolve_door_positions`), and cut openings (`cut_openings`) to produce `walls_with_openings`.  
   - **Applicability:** Required for complete models (e.g., `R05`, `R10`).  
   - **Counterexample:** Trajectory `R02` published without resolving door positions, leading to rejection.  

5. **Publication Conditions**  
   - **Rule:** Publish only when all required outputs (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`) are present in the inventory.  
   - **Applicability:** Ensures valid delivery (e.g., `R01`, `R10`).  
   - **Counterexample:** Trajectory `R04` published prematurely, resulting in rejection.  

**Unresolved Cases:**  
- **Order of Door Positioning:** Some tasks (e.g., `R03`, `R06`) resolved door positions without wall extrusion, while others (e.g., `R02`, `R10`) required it. This suggests conditional dependencies based on task goals.  
- **Redundant Steps:** Trajectories like `R05` and `R10` included `build_wall_footprints` and `extrude_walls`, but `R01` skipped them. The skill must allow skipping these steps if starting stock includes pre-extruded walls.  

**Skill Summary:**  
This workflow ensures alignment of fragments, wall network construction, room tracing, and targeted processing (floor slabs or walls with openings). It prioritizes sequential dependencies and validates outputs before publication, avoiding premature or missing steps. Trajectories with unresolved cases (e.g., door positioning order) require further analysis for task-specific rules.