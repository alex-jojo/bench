

# Skill: Complete Model Assembly Workflow for FP12

## Application Procedure
1. **Start with foundational assets**: Use `assembled_plan` and `metric_mosaic` from `starting_stock` as input references.
2. **Generate wall footprints**: Execute `build_wall_footprints` to create `wall_footprints` (required for wall extrusion).
3. **Extrude walls**: Run `extrude_walls` to produce `wall_solids` (structural walls).
4. **Refine wall network**: Apply `split_intersections` (produces `split_axes`) and `weld_endpoints` (produces `wall_network`) to define wall geometry.
5. **Trace rooms**: Use `trace_rooms` to generate `room_boundaries` (required for floor slabs).
6. **Resolve door positions**: Call `resolve_door_positions` after `wall_network` and `split_axes` to determine opening coordinates.
7. **Cut openings**: Execute `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`.
8. **Build floor slabs**: Run `build_floor_slabs` after `room_boundaries` to generate `floor_slabs`.
9. **Publish**: Confirm all required outputs (`assembled_plan`, `floor_slabs`, `walls_with_openings`) are present before using `publish`.

## Conditional Rules
- **Wall extrusion prerequisite**: `extrude_walls` must precede `resolve_door_positions` and `cut_openings` (R02, R05, R09, R17, R18, R19).
- **Door positioning dependency**: `resolve_door_positions` requires `wall_network` (from `weld_endpoints`) and `split_axes` (R01, R07, R14, R18).
- **Openings integration**: `cut_openings` depends on both `wall_solids` (from `extrude_walls`) and `door_positions` (R02, R05, R17, R18).
- **Floor slab sequence**: `build_floor_slabs` must follow `trace_rooms` (R03, R08, R15) and is independent of `walls_with_openings` (R16).
- **Final validation**: `publish` requires all deliverables (`floor_slabs`, `walls_with_openings`, `assembled_plan`) to be in inventory (R04, R20).

## Unresolved Cases
- **Alternative wall data**: Could `wall_network` (from starting stock) replace `build_wall_footprints` for extrusion? Evidence does not confirm this (R06, R13).
- **Predefined openings**: If `door_positions` were already available, could `resolve_door_positions` be skipped? Trajectory R14 rules this out (missing `door_positions` caused failure).
- **Floor slab dependencies**: Does `build_floor_slabs` require `walls_with_openings`? R16 confirms it is not mandatory, but R16’s failure was due to missing `floor_slabs`, not `walls_with_openings`.

## Exceptions
- **Calibration tools**: `calibrate_east_sheet`, `calibrate_west_sheet`, and `calibrate_mosaic` are not required in this instance (R03, R15).
- **Redundant steps**: `split_intersections` and `weld_endpoints` are explicitly required for `resolve_door_positions` (R01, R14), but their omission in some trajectories (R08) does not invalidate this rule.

This skill is instance-specific to FP12 and assumes starting_stock contains `assembled_plan`, `metric_mosaic`, and `source_sheets`. Adjustments may be needed for other configurations.