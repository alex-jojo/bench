

### Skill: Sequential Processing for Floor-Plan Deliverables  
**Supported Rules:**  
1. **Calibration First:** Begin with `calibrate_mosaic` or `stitch_sheets` to align fragments if `assembled_plan` is not in starting_stock.  
2. **Axis Extraction:** Use `extract_wall_axes` to derive wall axes, followed by `split_intersections` and `weld_endpoints` to form a coherent wall network (`wall_network`).  
3. **Footprint & Extrusion:** Build wall footprints (`build_wall_footprints`) and extrude walls (`extrude_walls`) to create `wall_solids`.  
4. **Room Boundaries:** Trace rooms (`trace_rooms`) to identify boundaries (`room_boundaries`), then resolve door positions (`resolve_door_positions`) to generate `door_positions`.  
5. **Openings & Finalization:** For `walls_with_openings`, cut openings (`cut_openings`) after resolving door positions. Always publish only when all required outputs (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`) are in the inventory.  

**Applicability:**  
- **Door Position Table (door_positions):** Skip wall extrusion; focus on `resolve_door_positions` after axis processing.  
- **Room Floors (floor_slabs):** After tracing rooms, directly use `build_floor_slabs`.  
- **Complete Model (complete_model):** Requires all prior steps, including `cut_openings`.  

**Unresolved Cases:**  
- **Missing Prerequisites:** If `assembled_plan` is absent, `stitch_sheets` must precede calibration.  
- **Order Sensitivity:** `trace_rooms` must occur after `wall_network` is formed; otherwise, publication fails (e.g., R07).  
- **Resource Constraints:** Ensure sufficient work units; avoid redundant steps (e.g., repeating `split_intersections`).  

**Citations:**  
- **Success:** R01 (door_positions), R05 (walls_with_openings), R10 (complete_model).  
- **Failure:** R03 (missing `trace_rooms`), R04 (unresolved door positions), R07 (failed `trace_rooms`).  

This skill ensures logical flow, avoids irreversible failures, and optimizes steps for minimal calls.