

### Reusable Skill for Floor-Plan Work Orders

**Supported Rules**  
1. **Door Position Table (`door_positions`)**:  
   - **Required Chain**:  
     `calibrate_east/west_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `publish`.  
   - **Prerequisites**: Ensure `assembled_plan`, `split_axes`, and `wall_network` are in inventory before resolving door positions.  
   - **Counterexample**: R05 failed because `resolve_door_positions` was called without `wall_network` (missing `weld_endpoints`).  

2. **Room Floors (`floor_slabs`)**:  
   - **Required Chain**:  
     `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` → `publish`.  
   - **Prerequisites**: `wall_footprints` and `room_boundaries` must be completed before `build_floor_slabs`.  
   - **Counterexample**: R07 failed by skipping `build_wall_footprints` and `trace_rooms`, leaving `floor_slabs` unprepared.  

3. **Wall Model with Openings (`walls_with_openings`)**:  
   - **Required Chain**:  
     `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
   - **Prerequisites**: `wall_solids` (from `extrude_walls`) and `door_positions` must precede `cut_openings`.  
   - **Counterexample**: R03 failed by omitting `extrude_walls`, leaving `wall_solids` incomplete for `cut_openings`.  

**Unresolved Alternatives**  
- **`complete_model`**: Requires both `floor_slabs` and `walls_with_openings`. Trajectories (e.g., R08, R09) show that combining the two chains works, but the exact order of `trace_rooms` and `cut_openings` may vary.  
- **Inventory Checks**: Always confirm `required_output` is in `available_outputs` before `publish` (e.g., R04 failed due to missing `walls_with_openings`).  

**Action Plan**  
- Use `inspect` to validate inventory and prerequisites before critical steps (e.g., `weld_endpoints`, `cut_openings`).  
- Prioritize processing dependencies in the order:  
  `calibrate_sheets` → `stitch` → `axes/split/weld` → `footprints/extrude` → `resolve/cut` → `publish`.  

**Citations**  
- Successful examples: R01 (door), R02 (floor), R06 (walls), R12 (floor), R14 (walls).  
- Failed cases: R03 (missing `extrude_walls`), R04 (incomplete `walls_with_openings`), R05 (missing `wall_network`).