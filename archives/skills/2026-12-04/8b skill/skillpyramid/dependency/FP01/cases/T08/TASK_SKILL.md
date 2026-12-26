# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using structural analysis of source sheets, ensuring all dependencies are met before final publication.

## Possible Strategies
1. **Source Sheet Preparation**: Begin with source_sheets in starting_stock
2. **Structural Analysis**: 
   - Extract wall axes from source sheets
   - Split axes at intersections
   - Weld endpoints into a coherent network
3. **Room Identification**: Trace enclosed rooms from wall network
4. **Floor Slab Construction**: Build slabs using validated room boundaries and wall network
5. **Final Validation**: Confirm all required outputs before publication

## Retrieved Lessons
- **Critical Dependencies**: 
  - `build_floor_slabs` requires both `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`)
  - Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) are optional if source_sheets are already processed
- **Sequential Processing**: 
  - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`
  - Skipping any step in this chain invalidates the workflow
- **Publication Requirement**: 
  - `floor_slabs` must be present in inventory before using `publish`

## Execution Checklist
- [ ] **Initial Inspection**: Confirm `source_sheets` in starting_stock using `inspect`
- [ ] **Wall Axis Extraction**: Execute `extract_wall_axes` to generate `wall_axes`
- [ ] **Intersection Handling**: Run `split_intersections` to produce `split_axes`
- [ ] **Network Construction**: Use `weld_endpoints` to create `wall_network`
- [ ] **Room Boundary Tracing**: Perform `trace_rooms` to obtain `room_boundaries`
- [ ] **Floor Slab Building**: Execute `build_floor_slabs` with `room_boundaries` and `wall_network`
- [ ] **Final Validation**: Use `inspect` to confirm `floor_slabs` in inventory
- [ ] **Submission**: Call `publish` when all required outputs are confirmed

## Cautions
- **Order Sensitivity**: Deviating from the sequence (e.g., skipping `split_intersections`) voids the workflow
- **Dependency Risks**: Missing `room_boundaries` or `wall_network` prevents `build_floor_slabs`
- **Resource Limits**: Monitor work_units (12 available) and remaining_calls (14)
- **Calibration Note**: Calibration steps may be omitted if source_sheets are already processed

Current observations and environment feedback always override this skill.