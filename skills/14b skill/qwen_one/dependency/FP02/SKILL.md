

### Reusable Skill for Floor-Plan Work Orders

**Rule 1: Door Position Table (door_positions)**  
- **Required Steps**:  
  1. `calibrate_mosaic` (if not already in starting_stock)  
  2. `extract_wall_axes` → `split_intersections` → `weld_endpoints` (to form wall_network)  
  3. `resolve_door_positions` (finalizes door_positions)  
- **Submission**: Publish only after `door_positions` is confirmed in inventory.  
- **Counterexample**: R07 failed because `resolve_door_positions` was called without completing wall_network (missing `weld_endpoints`).  

**Rule 2: Room Floors (floor_slabs)**  
- **Required Steps**:  
  1. `split_intersections` → `weld_endpoints` (to form wall_network)  
  2. `trace_rooms` (identifies room_boundaries)  
  3. `build_floor_slabs` (generates floor_slabs)  
- **Submission**: Publish only after `floor_slabs` is confirmed.  
- **Counterexample**: R02 failed by skipping `build_floor_slabs` after tracing rooms.  

**Rule 3: Wall Model (walls_with_openings)**  
- **Required Steps**:  
  1. `split_intersections` → `weld_endpoints` (wall_network)  
  2. `build_wall_footprints` → `extrude_walls` (creates wall_solids)  
  3. `resolve_door_positions` → `cut_openings` (generates walls_with_openings)  
- **Submission**: Publish only after `walls_with_openings` is confirmed.  
- **Counterexample**: R03 failed by skipping `extrude_walls` and `cut_openings`.  

**Rule 4: Complete Model (complete_model)**  
- **Required Steps**:  
  Combine dependencies for **both** `floor_slabs` (Rule 2) and `walls_with_openings` (Rule 3).  
- **Submission**: Publish only when both `floor_slabs` and `walls_with_openings` are confirmed.  
- **Counterexample**: R04 failed by omitting `extrude_walls` and `cut_openings` (Rule 3 steps).  

**Unresolved Cases**:  
- `calibrate_mosaic` is optional if `assembled_plan` is already in starting_stock (e.g., R05 succeeded without it).  
- `trace_rooms` is not required for wall models (Rule 3) but is critical for floor slabs (Rule 2).  

**Action Plan**:  
1. Identify the target deliverable (door_positions, floor_slabs, walls_with_openings, or complete_model).  
2. Validate starting_stock for pre-existing artifacts (e.g., assembled_plan, wall_axes).  
3. Execute required steps in dependency order, avoiding redundant operations.  
4. Confirm all required outputs are in inventory before calling `publish`.