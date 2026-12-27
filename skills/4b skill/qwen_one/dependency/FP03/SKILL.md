

### Skill: **Determine Required Processing Sequence for Floor-Plan Deliverables**

**Rules and Applicability:**
1. **Floor Slabs (`floor_slabs`):**  
   - **Sequence:** Calibrate sheets (`calibrate_east_sheet`, `calibrate_west_sheet`), stitch sheets (`stitch_sheets`), extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), weld endpoints (`weld_endpoints`), trace rooms (`trace_rooms`), build floor slabs (`build_floor_slabs`).  
   - **Publish:** Only after `floor_slabs` is in `available_outputs`.  
   - **Counterexample:** Trajectory `R02` failed because it skipped `trace_rooms` and `build_floor_slabs`, leading to rejection.

2. **Door Positions (`door_positions`):**  
   - **Sequence:** Calibrate sheets, stitch sheets, extract wall axes, split intersections, weld endpoints, trace rooms, resolve door positions (`resolve_door_positions`).  
   - **Publish:** Only after `door_positions` is in `available_outputs`.  
   - **Counterexample:** Trajectory `R06` failed because it skipped `resolve_door_positions` and published prematurely.

3. **Walls with Openings (`walls_with_openings`):**  
   - **Sequence:** Extrude walls (`extrude_walls`), trace rooms, resolve door positions, cut openings (`cut_openings`).  
   - **Publish:** Only after `walls_with_openings` is in `available_outputs`.  
   - **Counterexample:** Trajectory `R04` failed because it skipped `resolve_door_positions` before cutting openings.

4. **Complete Model (`complete_model`):**  
   - **Sequence:** Build wall footprints (`build_wall_footprints`), extrude walls, trace rooms, build floor slabs, resolve door positions, cut openings.  
   - **Publish:** Only after all components (`floor_slabs`, `walls_with_openings`, `door_positions`) are in `available_outputs`.  
   - **Counterexample:** Trajectory `R15` failed because it skipped `build_wall_footprints` before resolving door positions.

**Unresolved Cases:**  
- **`complete_model`** requires both `floor_slabs` and `walls_with_openings`, but some trajectories (e.g., R09) omitted intermediate steps (e.g., `build_wall_footprints`) without failure, suggesting flexibility in order.  
- **`door_positions`** may sometimes be resolved before `walls_with_openings` (e.g., R03), but this is not strictly required for publication.

**Key Insight:**  
Publication is only valid when all required outputs are explicitly present in `available_outputs`. Repeating steps or missing critical processing (e.g., `trace_rooms`, `resolve_door_positions`) voids the candidate and ends the order.