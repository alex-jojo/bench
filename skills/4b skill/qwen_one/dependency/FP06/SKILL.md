

**Skill: Systematic Floor-Plan Construction via Sequential Processing**  
**Rules:**  
1. **Order of Operations:**  
   - **Extract wall axes** (`extract_wall_axes`) → **Split intersections** (`split_intersections`) → **Weld endpoints** (`weld_endpoints`) → **Build wall footprints** (`build_wall_footprints`) → **Trace rooms** (`trace_rooms`) → **Resolve door positions** (`resolve_door_positions`) → **Extrude walls** (`extrude_walls`) → **Cut openings** (`cut_openings`).  
   - **Publish** (`publish`) only after all required outputs (e.g., `door_positions`, `floor_slabs`, `walls_with_openings`) are confirmed in `available_outputs`.  

2. **Dependency Checks:**  
   - Ensure `assembled_plan` and `metric_mosaic` are available in `starting_stock` or generated via `stitch_sheets`/`calibrate_mosaic`.  
   - Validate that `wall_axes` and `split_axes` are available before proceeding to `weld_endpoints` or `build_wall_footprints`.  

3. **Conflict Resolution:**  
   - If `resolve_door_positions` is skipped, **cut_openings** fails (e.g., R03, R04).  
   - If `trace_rooms` is omitted, `build_floor_slabs` cannot complete (e.g., R06, R07).  

**Unresolved Cases:**  
- **R08** failed due to `trace_rooms` being skipped, but `stitch_sheets` was used early, which is not required for all targets.  
- **R13** failed despite `weld_endpoints` and `build_wall_footprints` being completed, suggesting missing intermediate steps (e.g., `extrude_walls`).  

**Applicability:**  
- **Success Cases (R01, R02, R05, R10, R11, R12, R14, R16, R18, R20):** Followed the sequential rule set with no skipped steps.  
- **Failure Cases (R03, R04, R06, R07, R08, R09, R13, R15, R17, R19):** Missed critical steps (e.g., `resolve_door_positions` before `cut_openings`, `trace_rooms` before `build_floor_slabs`).  

**Conclusion:**  
This skill ensures minimal calls by strictly adhering to the required sequence, validating dependencies, and avoiding premature publication. Resolved conflicts include prioritizing door positioning and room tracing, while unresolved cases highlight the need for dynamic step validation based on target requirements.