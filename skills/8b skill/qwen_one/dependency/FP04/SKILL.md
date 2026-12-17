

### Skill: Wall Processing and Output Generation for Floor-Plan Tasks

**Supported Rules**  
1. **Wall Structure Preparation**:  
   - **Extract Wall Axes**: Use `extract_wall_axes` to define wall boundaries.  
   - **Split Intersections**: Use `split_intersections` to handle axis crossings.  
   - **Weld Endpoints**: Use `weld_endpoints` to join wall segments into a network.  
   - **Trace Rooms**: Use `trace_rooms` to identify room boundaries.  
   These steps are prerequisites for most outputs (e.g., `door_positions`, `floor_slabs`, `walls_with_openings`).  

2. **Output-Specific Processing**:  
   - **Door Positions**: After tracing rooms, use `resolve_door_positions` to locate openings.  
   - **Floor Slabs**: After tracing rooms, use `build_floor_slabs` to create room floors.  
   - **Walls with Openings**: After resolving door positions, use `cut_openings` to cut openings in walls.  
   - **Complete Model**: Combine wall processing (e.g., `build_wall_footprints`, `extrude_walls`) with floor slabs and openings.  

3. **Conditional Steps**:  
   - **Wall Footprints/Extrusion**: Required for `walls_with_openings` or `complete_model` (e.g., `build_wall_footprints`, `extrude_walls`).  
   - **Calibration**: `calibrate_mosaic` may be needed for alignment (e.g., in `door_positions` tasks).  

**Applicability**  
- **Required Output**: `door_positions`, `floor_slabs`, `walls_with_openings`, or `complete_model`.  
- **Starting Stock**: Must include `assembled_plan`, `metric_mosaic`, and `source_sheets` (or derived outputs like `wall_axes`).  

**Unresolved Cases**  
- **Order of `trace_rooms` and `resolve_door_positions`**: Some trajectories (e.g., R05) trace rooms before resolving door positions, while others (e.g., R01) do the reverse. This may depend on prior outputs or tool dependencies.  
- **Variations in Wall Preparation**: Some tasks (e.g., R10, R12) require additional steps like `build_wall_footprints` and `extrude_walls`, which are not universally needed.  

**Example Workflow**  
1. `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` →  
2. Depending on output:  
   - `resolve_door_positions` → `cut_openings` (for `walls_with_openings`).  
   - `build_floor_slabs` (for `floor_slabs`).  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` (for `complete_model`).  

**Notes**  
- Avoid redundant steps (e.g., repeating `weld_endpoints` or `trace_rooms`).  
- Use `inspect` to validate inventory before critical steps like `publish`.  
- Ensure `publish` is called only when all required outputs (e.g., `door_positions`, `walls_with_openings`) are available.