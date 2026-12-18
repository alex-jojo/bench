# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in architectural drawings by sequentially processing wall structures, calibrating coordinate systems, and ensuring prerequisite outputs are available.

## Possible Strategies
1. Calibrate east and west fragments to create aligned coordinate systems
2. Stitch sheets to form a unified plan view
3. Extract and split wall axes for spatial analysis
4. Form wall network and trace rooms for boundary definitions
5. Extrude walls to create full-height solids
6. Cut openings using resolved door positions
7. Finalize door positions in model coordinates
8. Publish deliverable once all requirements are met

## Retrieved Lessons
- **Calibration Requirement**: Both east and west fragments must be calibrated (`calibrate_east_sheet`, `calibrate_west_sheet`) before stitching (`stitch_sheets`) to ensure coordinate alignment.
- **Sequential Dependencies**: Wall processing must follow this order: extract axes → split intersections → weld endpoints → trace rooms. Missing any step voids the workflow.
- **Opening Precedence**: `cut_openings` must execute before `resolve_door_positions` to provide `walls_with_openings` as input.
- **Publication Constraints**: `publish` requires all structural elements (`floor_slabs`, `walls_with_openings`) to be present in inventory.

## Execution Checklist
- [ ] Confirm `source_sheets` are available in starting stock
- [ ] Execute `calibrate_east_sheet` and `calibrate_west_sheet` if east_metric/west_metric are missing
- [ ] Run `stitch_sheets` to produce `assembled_plan`
- [ ] Perform `extract_wall_axes` → `split_intersections` → `weld_endpoints` for wall network
- [ ] Trace rooms with `trace_rooms` to generate `room_boundaries`
- [ ] Extrude walls using `extrude_walls` to create `wall_solids`
- [ ] Cut openings with `cut_openings` to produce `walls_with_openings`
- [ ] Resolve door positions using `resolve_door_positions` (requires `wall_network` and `room_boundaries`)
- [ ] Verify `door_positions` is in available_outputs
- [ ] Use `publish` only when all required artifacts are confirmed

## Cautions
- Missing wall axes or room boundaries will block door position calculation
- Coordinate calibration must precede position resolution
- Requires complete source sheet assembly before processing
- Publication fails if any structural component is missing
- Do not skip `cut_openings` even if door positions seem derivable
- Starting stock may already contain some fragments (e.g., `east_metric`)

Current observations and environment feedback always override this skill.