

### Reusable Skill: Floor-Plan Processing Workflow

**Rule 1: Deliverable-Driven Processing Order**  
For **door_positions**, execute:  
`extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions`  
*(Trajectory R01, R06, R13)*  

For **floor_slabs**, execute:  
`extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs`  
*(Trajectory R02, R12, R14, R16)*  

For **walls_with_openings** or **complete_model**, execute:  
`extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings`  
*(Trajectory R05, R11, R18, R20)*  

**Rule 2: Prerequisite Validation Before Submission**  
- **door_positions** requires `resolve_door_positions` in inventory.  
- **floor_slabs** requires `trace_rooms` and `build_floor_slabs`.  
- **walls_with_openings** requires `cut_openings`.  
- **complete_model** requires **all** of:  
  `walls_with_openings`, `floor_slabs`, `room_boundaries` *(Trajectory R10, R14, R16)*  

**Rule 3: Inventory Reuse**  
Skip redundant steps if starting_stock includes:  
- `assembled_plan` and `metric_mosaic` → skip `calibrate_mosaic`  
- `wall_axes` and `split_axes` → skip `extract_wall_axes` and `split_intersections`  
*(Trajectory R06, R07, R13)*  

**Unresolved Cases**  
- `stitch_sheets` and `calibrate_east/west_sheet` are unused in all trajectories. Their role is unclear.  
- `inspect` tool is never invoked explicitly, though it’s listed in tools.  

**Counterexample**  
Trajectory R03 failed to publish `complete_model` because it skipped `trace_rooms` and `build_floor_slabs` after `cut_openings`, violating Rule 2.  

**Action Plan**  
1. Parse the target deliverable.  
2. Apply the corresponding processing chain (Rules 1–2).  
3. Verify required outputs are in inventory before calling `publish`.  
4. Skip redundant steps based on starting_stock (Rule 3).