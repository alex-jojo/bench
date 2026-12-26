---
name: dependency-fp10-r14
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Sequence of Operations for Complete Model Assembly**  
- **Established Rule**: To achieve a `complete_model`, the following steps must be executed in sequence:  
  1. `trace_rooms` → `room_boundaries`  
  2. `build_floor_slabs` → `floor_slabs`  
  3. `build_wall_footprints` → `wall_footprints`  
  4. `extrude_walls` → `wall_solids`  
  5. `cut_openings` → `walls_with_openings`  
  6. `publish` → `complete_model`  

- **Applicability**: This sequence is valid when the starting inventory includes `assembled_plan`, `door_positions`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network` (as in trajectory R14). These outputs are prerequisites for the required operations.  

- **Unraveled Possibilities**:  
  - **Ruled Out**: The trajectory confirms that `extrude_walls` (not `wall_solids` directly) is required to generate 3D wall solids. Skipping `extrude_walls` would void the process (as per the irreversible failure rule).  
  - **Untested**: Alternative paths (e.g., using `wall_network` instead of `build_wall_footprints`) are not ruled out but are not demonstrated here.  

- **Alternative Explanations**:  
  - The `metric_mosaic` and `assembled_plan` from the starting stock may implicitly satisfy calibration and registration steps, reducing the need for `calibrate_east_sheet`/`calibrate_west_sheet`/`stitch_sheets`.  
  - The `door_positions` in the starting stock may already align with `walls_with_openings`, but the trajectory explicitly uses `cut_openings`, suggesting a dependency on resolved door positions.  

- **Limitation**: This sequence is derived from a single successful trajectory (R14) and cannot generalize to all cases. Other workflows may exist depending on starting inventory or task constraints.  

**Citation**: Trajectory R14 (steps 1–6) demonstrates this sequence, with `process_score` reaching 1.0 upon publication.
