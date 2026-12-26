

# Floor-Plan Completion Skill for Door-Openings and Floor Slabs

## Application Procedure
1. **Calibration**: Use `calibrate_mosaic` to establish a unified metric framework (`metric_mosaic`) before wall axis processing.  
2. **Wall Axes**: Execute `extract_wall_axes` to define wall axes, followed by `split_intersections` and `weld_endpoints` to create a coherent `wall_network`.  
3. **Wall Construction**: Build `wall_footprints` and extrude walls via `extrude_walls` to generate `wall_solids`.  
4. **Door Positioning**: Resolve door positions with `resolve_door_positions` (requires `wall_network`) to produce `door_positions`.  
5. **Openings**: Cut openings using `cut_openings` (requires `wall_solids` and `door_positions`) to generate `walls_with_openings`.  
6. **Room Boundaries**: Trace rooms with `trace_rooms` to define `room_boundaries`.  
7. **Floor Slabs**: Build floor slabs via `build_floor_slabs` (requires `room_boundaries` and `wall_solids`).  
8. **Publish**: Use `publish` only when all deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `metric_mosaic`, `assembled_plan`) are in inventory.  

---

## Conditional Rules
- **Calibration First**: `calibrate_mosaic` must precede `extract_wall_axes` (R01, R02, R09).  
- **Axis Preparation**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` is mandatory for `wall_network` (R01, R02, R09).  
- **Extrusion Dependency**: `extrude_walls` requires `wall_footprints` and a validated `wall_network` (R04, R06, R14).  
- **Door Positioning**: `resolve_door_positions` depends on `wall_network` and must precede `cut_openings` (R03, R07, R13).  
- **Floor Slabs**: `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`) and `wall_solids` (R02, R05, R11).  
- **Publication**: `publish` is invalid without `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `metric_mosaic` (R02, R08, R15).  

---

## Unresolved Cases
1. **Alternative Calibration**: Using `calibrate_east_sheet`/`calibrate_west_sheet` instead of `calibrate_mosaic` may be valid but is untested (R01, R14).  
2. **Pre-Existing Networks**: If `wall_network` is already present, `split_intersections` and `weld_endpoints` might be omitted (R01, R02).  
3. **Floor Slab Alternatives**: Could `floor_slabs` be derived from `wall_solids`? Evidence rules this out (R02, R15).  
4. **Missing Calibration**: If `metric_mosaic` is absent, does `assembled_plan` suffice? Trajectory R04 suggests this is insufficient (R04, R16).  

---

## Exceptions and Precedence
- **Failed Trajectories**:  
  - Omitting `build_floor_slabs` or `cut_openings` results in publication rejection (R02, R03, R08).  
  - Skipping `calibrate_mosaic` or `split_intersections` invalidates downstream steps (R01, R04).  
- **Redundant Steps**: `stitch_sheets` and `calibrate_east_sheet` are in starting stock but unused in validated workflows (R01, R16).  

---

## Output Requirements
- **Mandatory Deliverables**:  
  - `floor_slabs` (via `build_floor_slabs`)  
  - `walls_with_openings` (via `cut_openings`)  
  - `room_boundaries` (via `trace_rooms`)  
  - `metric_mosaic` (via `calibrate_mosaic`)  
- **Optional but Required**: `assembled_plan` and `source_sheets` are in starting stock but not explicitly used in validated workflows (R01, R16).  

---

## Notes
- This skill applies to workflows requiring a complete model with doors, rooms, and calibrated metrics.  
- Generalization requires validation in other contexts (e.g., varying starting stock or deliverables).  
- Conflicts between steps (e.g., `split_intersections` vs. `weld_endpoints` order) are resolved by precedence in validated trajectories (R01, R09).  

---  
*Finalize with `publish` only when all prerequisites are confirmed via `inspect`.*