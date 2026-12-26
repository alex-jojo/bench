

# Markdown Skill: Complete Model Assembly Workflow for FP12

## Application Procedure
1. **Initialize Inventory**: Confirm starting_stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`.
2. **Calibrate Mosaic**: Execute `calibrate_mosaic` to align fragments (required for wall geometry resolution).
3. **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes`.
4. **Split Intersections**: Use `split_intersections` to create `split_axes` (mandatory for wall network formation).
5. **Weld Endpoints**: Apply `weld_endpoints` to form `wall_network` (critical for room boundary detection).
6. **Trace Rooms**: Execute `trace_rooms` to produce `room_boundaries` (required for floor slab construction).
7. **Build Wall Footprints**: Run `build_wall_footprints` to generate `wall_footprints` (prerequisite for extrusion).
8. **Extrude Walls**: Use `extrude_walls` to create `wall_solids` (mandatory for door positioning and openings).
9. **Resolve Door Positions**: Apply `resolve_door_positions` to determine `door_positions` (requires `wall_solids`).
10. **Cut Openings**: Execute `cut_openings` to produce `walls_with_openings` (depends on `wall_solids` and `door_positions`).
11. **Build Floor Slabs**: Run `build_floor_slabs` using `room_boundaries` (requires `trace_rooms` output).
12. **Publish**: Use `publish` only when `walls_with_openings` and `floor_slabs` are confirmed in inventory.

## Conditional Rules
- **Mandatory Sequence**:  
  `calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is required for floor slabs.  
  `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required for walls_with_openings.  
- **Dependency Checks**:  
  - `resolve_door_positions` cannot execute without `wall_solids` (from `extrude_walls`).  
  - `cut_openings` requires both `wall_solids` and `door_positions` (from `resolve_door_positions`).  
  - `build_floor_slabs` depends on `room_boundaries` (from `trace_rooms`).  
- **Tool Constraints**:  
  - `publish` is invalid without `walls_with_openings` and `floor_slabs`.  
  - `calibrate_mosaic` is critical for aligning fragments; omitting it leaves `assembled_plan` uncalibrated.  

## Unresolved Cases
- **Alternative Paths**:  
  - Could `trace_rooms` be skipped if `room_boundaries` are pre-defined? Not tested in FP12.  
  - Could `cut_openings` bypass `resolve_door_positions` if door positions are hardcoded? Evidence rules this out.  
- **Tool Redundancy**:  
  - `stitch_sheets` or `calibrate_east_sheet` may be unnecessary if `assembled_plan` is already calibrated.  
  - `split_intersections` might be skipped if axes are pre-split, but FP12 required it.  
- **Order Ambiguity**:  
  - Could `build_wall_footprints` precede `extrude_walls`? FP12’s trajectory confirms `build_wall_footprints` is required for extrusion.  

## Resolved Cases
- **Critical Dependencies**:  
  - `walls_with_openings` is mandatory for `publish` in FP12.  
  - `floor_slabs` must be built after `trace_rooms` and `room_boundaries` are confirmed.  
- **Irreversible Failures**:  
  - Omitting `split_intersections` or `weld_endpoints` invalidates `wall_network`, blocking subsequent steps.  
  - Missing `wall_solids` or `door_positions` voids `cut_openings` and `walls_with_openings`.  

## Notes
- This workflow is tailored to FP12’s starting_stock and trajectory patterns. Generalization to other instances may require adjustments.  
- All steps must be executed in order; skipping or reordering invalidates dependencies.  
- Use `inspect` to validate inventory states before critical steps (e.g., `publish`).