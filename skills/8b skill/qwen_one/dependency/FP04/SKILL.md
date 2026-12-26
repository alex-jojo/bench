

### Reusable Skill: Floor-Plan Processing Pipeline

**Supported Rules:**
1. **Wall Network Formation**  
   - *Applicability:* Required for all wall-related tasks (walls_with_openings, wall_model).  
   - *Steps:*  
     - Extract wall axes (`extract_wall_axes`).  
     - Split intersections (`split_intersections`).  
     - Weld endpoints (`weld_endpoints`).  
   - *Counterexample:* Trajectory R02 failed due to missing wall_network, leading to invalid wall_solids.  

2. **Room Boundaries and Floor Slabs**  
   - *Applicability:* Required for room floors (`floor_slabs`).  
   - *Steps:*  
     - Trace rooms (`trace_rooms`).  
     - Build floor slabs (`build_floor_slabs`).  
   - *Counterexample:* Trajectory R07 failed to trace rooms, skipping `build_floor_slabs` and rejecting publication.  

3. **Door Positioning and Openings**  
   - *Applicability:* Required for door tables (`door_positions`) and walls_with_openings.  
   - *Steps:*  
     - Resolve door positions (`resolve_door_positions`).  
     - Cut openings (`cut_openings`).  
   - *Counterexample:* Trajectory R04 failed to resolve door positions before cutting openings, leading to rejected publication.  

4. **Wall Construction**  
   - *Applicability:* Required for wall_model and complete_floor-plan.  
   - *Steps:*  
     - Build wall footprints (`build_wall_footprints`).  
     - Extrude walls (`extrude_walls`).  
   - *Counterexample:* Trajectory R06 skipped wall footprints, leading to invalid wall_solids.  

5. **Assembled Plan Calibration**  
   - *Applicability:* Required if initial stock lacks `assembled_plan`.  
   - *Steps:*  
     - Stitch sheets (`stitch_sheets`).  
     - Calibrate mosaic (`calibrate_mosaic`).  
   - *Counterexample:* Trajectory R08 failed due to missing `assembled_plan`, causing `resolve_door_positions` to fail.  

**Unresolved Cases:**  
- **Variability in Starting Stock:** Trajectories with missing `assembled_plan` (e.g., R08) require calibration steps, while others assume it is pre-existing.  
- **Order of Wall vs. Floor Tasks:** Conflicting dependencies arise when prioritizing walls (`extrude_walls`) vs. floors (`build_floor_slabs`). Trajectory R10 resolved this by building floors after walls.  

**Publication Rule:**  
- Only publish when all required outputs (e.g., `walls_with_openings`, `floor_slabs`, `door_positions`) are in inventory.  
- *Counterexample:* Trajectory R02 published prematurely, leading to rejection.  

**Skill Summary:**  
This skill ensures robust processing by prioritizing wall network formation, room tracing, and sequential door/opening resolution. It adapts to starting stock variations and avoids premature publication. Unresolved cases involve balancing wall/floor construction order and handling missing calibration steps.