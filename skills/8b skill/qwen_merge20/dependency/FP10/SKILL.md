

# Floor-Plan Model Assembly Skill for FP10

## Application Procedure
1. **Assemble Plan**: Use `stitch_sheets` to create `assembled_plan` from `source_sheets` and `metric_mosaic` (from `calibrate_east_sheet`/`calibrate_west_sheet`).  
2. **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes` from `assembled_plan`.  
3. **Split Intersections**: Apply `split_intersections` to `wall_axes` to produce `split_axes`.  
4. **Weld Endpoints**: Execute `weld_endpoints` on `split_axes` to form `wall_network`.  
5. **Trace Rooms**: Use `trace_rooms` on `wall_network` to derive `room_boundaries`.  
6. **Build Wall Footprints**: Run `build_wall_footprints` to generate `wall_footprints` (required for `extrude_walls`).  
7. **Extrude Walls**: Apply `extrude_walls` to `wall_footprints` to produce `wall_solids`.  
8. **Resolve Door Positions**: Use `resolve_door_positions` (with `door_positions` from starting stock) to locate openings.  
9. **Cut Openings**: Execute `cut_openings` on `wall_solids` and `door_positions` to create `walls_with_openings`.  
10. **Build Floor Slabs**: Run `build_floor_slabs` on `room_boundaries` to generate `floor_slabs`.  
11. **Publish**: Submit the deliverable using `publish` only if all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) are confirmed in `available_outputs`.

---

## Conditional Rules
- **Sequence Dependency**:  
  - `cut_openings` requires `extrude_walls` (to generate `wall_solids`) and `resolve_door_positions` (to define openings).  
  - `build_floor_slabs` depends on `trace_rooms` (to create `room_boundaries`) and `extrude_walls` (to ensure wall geometry).  
  - `resolve_door_positions` must follow `extrude_walls` to leverage `wall_solids` for accurate positioning.  
  - `walls_with_openings` is a prerequisite for `complete_model` deliverables.  

- **Inventory Checks**:  
  - `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes` must be present before `split_intersections` or `weld_endpoints`.  
  - `wall_solids` must exist before `cut_openings` and `resolve_door_positions`.  
  - `room_boundaries` must be available to trigger `build_floor_slabs`.  

- **Single-Use Constraints**:  
  - Repeating steps or using missing inputs (e.g., no `wall_network`) voids the candidate.  
  - `build_floor_slabs` is mandatory for "room floors" deliverables (confirmed by R04/R06).  

---

## Unresolved Cases
1. **Alternative Paths**:  
   - Could `walls_with_openings` be generated without `build_wall_footprints` if `wall_solids` are pre-existing? Not tested in FP10.  
   - Is `floor_slabs` derivable from `assembled_plan` or `metric_mosaic` instead of `room_boundaries`? Evidence rules this out.  

2. **Tool Redundancy**:  
   - Is `split_intersections` necessary if `wall_network` is already present? Not tested, but FP10’s trajectory includes it.  
   - Could `resolve_door_positions` be skipped if door placements are inferred from `wall_network`? Trajectory R07 confirms it is required.  

3. **Generalization Limitations**:  
   - This skill applies only to FP10’s starting stock and deliverable requirements. Other workflows may differ.  
   - The necessity of `build_floor_slabs` for "room floors" is confirmed in FP10 but may not apply universally.  

---

## Citations
- **R01–R20**: Validate sequence dependencies (e.g., `extrude_walls` → `cut_openings`, `trace_rooms` → `build_floor_slabs`).  
- **R04/R06**: Confirm `build_floor_slabs` is mandatory for publication.  
- **R07/R13**: Prove `resolve_door_positions` and `cut_openings` are required for door openings.  
- **R18/R20**: Demonstrate `extrude_walls` as a prerequisite for `cut_openings`.  

This skill is context-specific to FP10 and assumes the starting_stock includes `assembled_plan`, `source_sheets`, `metric_mosaic`, and `wall_axes`. Adjustments may be needed for other instances.