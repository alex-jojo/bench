

```markdown
# Floor-Plan Model Completion Skill (FP02)

## Application Procedure
1. **Initialize Inventory**: Confirm starting_stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`.  
2. **Build Wall Footprints**: Execute `build_wall_footprints` to generate `wall_footprints` (required for `extrude_walls`).  
3. **Extrude Walls**: Run `extrude_walls` using `wall_footprints` to produce `wall_solids` (prerequisite for `cut_openings`).  
4. **Resolve Door Positions**: Apply `resolve_door_positions` after `weld_endpoints` (from `split_intersections` and `wall_network`) to determine `door_positions`.  
5. **Cut Openings**: Use `cut_openings` with `wall_solids` and `door_positions` to generate `walls_with_openings`.  
6. **Trace Rooms**: Execute `trace_rooms` using `walls_with_openings` and `wall_network` to create `room_boundaries`.  
7. **Build Floor Slabs**: Run `build_floor_slabs` after `trace_rooms` to produce `floor_slabs` (requires `room_boundaries`).  
8. **Publish**: Use `publish` only when all required outputs (`assembled_plan`, `metric_mosaic`, `walls_with_openings`, `room_boundaries`, `floor_slabs`) are confirmed in inventory.

## Conditional Rules
- **Wall Network Dependency**: `resolve_door_positions` and `trace_rooms` require `wall_network` (produced via `split_intersections` and `weld_endpoints`).  
- **Order of Operations**:  
  - `extrude_walls` must precede `cut_openings`.  
  - `trace_rooms` must follow `cut_openings` to account for openings in room boundaries.  
  - `build_floor_slabs` must occur after `trace_rooms` to align slabs with room boundaries.  
- **Publication Validity**: `publish` is invalid if any of `walls_with_openings`, `room_boundaries`, or `floor_slabs` are missing.  

## Unresolved Cases
- **Alternative Path for Door Positions**: Could `resolve_door_positions` be executed without `split_intersections` or `weld_endpoints` if `wall_network` is pre-existing? Evidence from R01 and R06 suggests this is not valid in this instance.  
- **Optional Calibration Steps**: Might `calibrate_east_sheet` or `calibrate_west_sheet` be skipped if `assembled_plan` is already present? Trajectory R01 shows `calibrate_mosaic` is required even with `assembled_plan`.  
- **Redundant Floor Slabs**: Could `build_floor_slabs` be omitted if the deliverable is 2D? R08 and R15 confirm it is mandatory for 3D "complete_model" deliverables.  
- **Parallel Processing**: Is reordering `split_intersections` or `weld_endpoints` permissible if `wall_network` is already in inventory? This remains untested but is not ruled out.  

## Preserved Alternatives
- **Pre-Existing Wall Solids**: If `wall_solids` are present from external sources, `extrude_walls` may be skipped.  
- **Direct Room Boundaries**: Could `room_boundaries` be derived without `trace_rooms` if `wall_network` is sufficient? R11 rules this out for this instance.  
- **Calibration Independence**: `calibrate_mosaic` might be optional if `assembled_plan` and `metric_mosaic` are already aligned.  

## Citation
This skill synthesizes validated sequences from trajectories R01–R20, prioritizing dependencies confirmed by successful publication and irreversible failure rules. Ambiguities are preserved as unresolved cases based on limited evidence.
```