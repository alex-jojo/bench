

### Reusable Skill: Floor and Wall Construction Workflow

**Supported Rules:**  
1. **Calibration and Assembly:**  
   - **Rule:** Begin by calibrating both east and west sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) to create a unified `assembled_plan`.  
   - **Applicability:** Required for all tasks involving coordinate alignment (e.g., `floor_slabs`, `walls_with_openings`).  
   - **Counterexample:** Trajectory R08 failed when skipping calibration, leading to missing `west_metric`.  

2. **Axis Processing:**  
   - **Rule:** Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a coherent `wall_network`.  
   - **Applicability:** Mandatory for room boundary identification and wall structure creation.  
   - **Counterexample:** R04 failed to trace rooms due to missing `wall_network`.  

3. **Room and Structure Generation:**  
   - **Rule:** Trace rooms (`trace_rooms`) to identify boundaries, then build floor slabs (`build_floor_slabs`) or walls (`build_wall_footprints`, `extrude_walls`).  
   - **Applicability:** Required for delivering `floor_slabs` or `walls_with_openings`.  
   - **Counterexample:** R02 skipped wall extrusion, resulting in incomplete `wall_solids`.  

4. **Opening and Finalization:**  
   - **Rule:** Resolve door positions (`resolve_door_positions`) and cut openings (`cut_openings`) only after walls are fully extruded.  
   - **Applicability:** Critical for `walls_with_openings` but optional for `floor_slabs`.  
   - **Counterexample:** R05 succeeded by including these steps, while R04 failed due to premature publication.  

**Unresolved Cases:**  
- **Missing Starting Stock:** Trajectories like R08 failed when required inputs (e.g., `wall_footprints`) were absent.  
- **Order Variability:** Some tasks (e.g., `complete_model`) require additional steps (e.g., `build_wall_footprints`) not needed for `floor_slabs`.  

**Key Observations:**  
- **Common Sequence:** Calibration → Assembly → Axis Processing → Room Tracing → Structure Building → Final Output.  
- **Failure Patterns:** Missing intermediates (e.g., `wall_network`) or incomplete steps (e.g., skipping wall extrusion) lead to publication rejections.  

**Applicability:** This skill applies to tasks requiring aligned plans, room boundaries, and structural elements, with adjustments for specific deliverables (e.g., floors vs. walls with openings).