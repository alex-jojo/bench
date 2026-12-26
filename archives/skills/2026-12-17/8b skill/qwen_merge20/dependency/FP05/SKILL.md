

# Floor-Plan Model Assembly Skill

## Application Procedure
1. **Stitch Sheets**: Use `stitch_sheets` to create `assembled_plan` from `east_metric` and `west_metric`.
2. **Extract Wall Axes**: Use `extract_wall_axes` on `assembled_plan` to produce `wall_axes`.
3. **Split Intersections**: Use `split_intersections` on `wall_axes` to generate `split_axes`.
4. **Weld Endpoints**: Use `weld_endpoints` on `split_axes` to form `wall_network`.
5. **Build Wall Footprints**: Use `build_wall_footprints` on `wall_network` to produce `wall_footprints`.
6. **Trace Rooms**: Use `trace_rooms` on `wall_network` to generate `room_boundaries`.
7. **Build Floor Slabs**: Use `build_floor_slabs` on `room_boundaries` to create `floor_slabs`.
8. **Extrude Walls**: Use `extrude_walls` on `wall_footprints` to produce `wall_solids`.
9. **Resolve Door Positions**: Use `resolve_door_positions` on `wall_network` to generate `door_positions`.
10. **Cut Openings**: Use `cut_openings` on `wall_solids` with `door_positions` to create `walls_with_openings`.
11. **Publish**: Use `publish` only when all required deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) are confirmed.

---

## Conditional Rules
- **Wall Network Formation**: `resolve_door_positions` must follow `weld_endpoints` (producing `wall_network`) to locate openings in model coordinates. This is critical for `walls_with_openings` and `door_positions` deliverables.
- **Floor Slab Dependency**: `build_floor_slabs` requires `room_boundaries` from `trace_rooms`, which depends on `wall_network` and `wall_footprints`. Skipping `trace_rooms` invalidates `floor_slabs`.
- **Wall Solids Requirement**: `cut_openings` and `resolve_door_positions` require `wall_solids` (from `extrude_walls`) for accurate door placement. Omitting `extrude_walls` blocks `walls_with_openings`.
- **Sequential Dependencies**:  
  - `resolve_door_positions` must precede `cut_openings` (trajectory R06).  
  - `trace_rooms` must precede `build_floor_slabs` (trajectory R07).  
  - `split_intersections` and `weld_endpoints` are prerequisites for `resolve_door_positions` (trajectory R11).
- **Submission Criteria**: `publish` is valid only when all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) are present in the inventory.

---

## Unresolved Cases
- **Alternative Pathways**:  
  - Trajectory R01 suggests `resolve_door_positions` may suffice without `extrude_walls` for certain deliverables, but this is instance-specific. Generalization is uncertain.  
  - Trajectory R02 confirms `trace_rooms` is required for `floor_slabs`, but no evidence rules out alternative methods (e.g., using `wall_network` directly).  
- **Tool Redundancy**:  
  - `build_wall_footprints` is required for `trace_rooms` (trajectory R07), but its necessity in workflows with pre-existing `wall_solids` remains untested.  
  - `split_intersections` is critical for `weld_endpoints`, but its omission may be permissible if `wall_network` is already available.  
- **Dependency Scope**:  
  - `calibrate_mosaic` or `calibrate_east_sheet` may be required for alignment in some workflows, but their absence in R01–R19 does not invalidate their use in other contexts.  
  - `door_positions` could theoretically be derived from `walls_with_openings` (if available), but this is untested.  

---

## Ruled Out Possibilities
- **Extrusion for Floor Slabs**: Trajectory R01 and R02 confirm `extrude_walls` is unnecessary for `floor_slabs`, but this is an exception. General workflows require `extrude_walls` for `walls_with_openings`.  
- **Parallel Processing**: No evidence supports parallel execution of steps like `trace_rooms` and `build_floor_slabs` without violating single-use constraints.  
- **Calibration Exceptions**: `calibrate_mosaic` is not required if `assembled_plan` and `split_axes` are already present in starting_stock (trajectories R01–R19).  

---

## Notes
- **Starting Stock**: All steps assume availability of `east_metric`, `west_metric`, `source_sheets`, and `assembled_plan` from starting_stock.  
- **Single-Use Constraints**: Repeating steps (e.g., `weld_endpoints`) voids the candidate, as observed in R02 and R07.  
- **Submission Validation**: Use `inspect` to verify all required outputs are present before invoking `publish`.  

This skill synthesizes the observed workflows, prioritizes validated sequences, and preserves exceptions where evidence is limited.