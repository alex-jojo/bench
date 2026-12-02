

### Skill: **Wall and Room Construction Workflow**

**Supported Rules:**  
1. **Prerequisite Sequence for Door Positions:**  
   - `trace_rooms` → `resolve_door_positions` (required for `door_positions`).  
   - **Counterexample:** R06 failed due to missing `resolve_door_positions` before publishing.  

2. **Wall Construction Pipeline:**  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `cut_openings` (for `walls_with_openings`).  
   - **Counterexample:** R02 failed to include `cut_openings`, violating the sequence.  

3. **Floor Slab Generation:**  
   - `trace_rooms` → `build_floor_slabs` (requires `room_boundaries`).  
   - **Counterexample:** R07 failed due to missing `build_floor_slabs` after tracing.  

4. **Interdependence of Axes and Networks:**  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `wall_network` (foundation for subsequent steps).  
   - **Counterexample:** R08 failed due to missing `wall_network` before `resolve_door_positions`.  

**Unresolved Cases:**  
- **Order of `trace_rooms` vs. `resolve_door_positions`:**  
  - R01 and R05 succeed with `trace_rooms` first, while R02 and R06 fail when `resolve_door_positions` is skipped.  
  - **Rule:** `trace_rooms` must precede `resolve_door_positions` for accurate positioning.  

- **Optional Steps for Specific Outputs:**  
  - `build_floor_slabs` is required for `floor_slabs` (R03, R11), but not for `walls_with_openings` (R05).  
  - **Rule:** Include `build_floor_slabs` only if `floor_slabs` is the target output.  

**Applicability:**  
- Use this skill for tasks requiring `door_positions`, `walls_with_openings`, or `floor_slabs`.  
- Validate inventory completeness before publishing (e.g., `walls_with_openings` requires `cut_openings`).  

**Citations:**  
- **R01, R03, R11:** Success via `trace_rooms` → `resolve_door_positions`/`build_floor_slabs`.  
- **R02, R06:** Failures due to missing critical steps (`cut_openings`, `resolve_door_positions`).  
- **R05, R14:** Success via `extrude_walls` → `resolve_door_positions` → `cut_openings`.  

**Note:** Always inspect inventory to confirm prerequisites (e.g., `wall_solids` for `cut_openings`). Unresolved conflicts (e.g., optional steps) require task-specific validation.