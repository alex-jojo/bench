

**Skill: Sequential Processing for Floor-Plan Deliverables**  
**Rules:**  
1. **Calibrate Mosaic First:** If `metric_mosaic` is not in starting stock, calibrate the assembled drawing (`calibrate_mosaic`) to enable subsequent operations.  
2. **Split Axes and Weld Endpoints:** Use `split_intersections` to split wall axes at crossings, then `weld_endpoints` to join coincident endpoints into a coherent wall network.  
3. **Resolve Door Positions or Trace Rooms:** For door-related outputs, use `resolve_door_positions`; for room-based outputs, use `trace_rooms` to identify room boundaries.  
4. **Build Walls/Floors:**  
   - For walls: `build_wall_footprints` → `extrude_walls` → `cut_openings` to create walls with openings.  
   - For floors: `trace_rooms` → `build_floor_slabs` to generate floor slabs for enclosed rooms.  
5. **Publish Only When Ready:** Submit via `publish` only after all required outputs (e.g., `door_positions`, `walls_with_openings`, `floor_slabs`) are confirmed in the inventory.  

**Applicability:**  
- **Success Cases:** R01, R03, R05, R10, R12, R14, R18, R19, R20 (all successful trajectories).  
- **Failure Cases:** R02, R06, R07, R08, R09, R11, R13, R15, R16, R17 (failures due to missing steps, redundant operations, or incorrect order).  

**Unresolved Alternatives:**  
- **Order Flexibility:** Some trajectories (e.g., R03) skip `calibrate_mosaic` when `metric_mosaic` is available.  
- **Optional Steps:** `trace_rooms` is skipped in R01 (door-focused) but required in R10 (room-focused).  
- **Redundant Operations:** R08 failed because `build_wall_footprints` was attempted after `wall_network` was already formed, violating the single-use rule.  

**Key Insight:**  
The skill emphasizes **prerequisite steps** (e.g., `split_intersections` → `weld_endpoints`) and **target-specific workflows** (e.g., `resolve_door_positions` for door tables, `build_floor_slabs` for room floors). It avoids repeating completed operations and ensures `publish` is called only when all required outputs are confirmed.