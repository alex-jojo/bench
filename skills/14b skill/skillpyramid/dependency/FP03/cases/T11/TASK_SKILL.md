# Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construction-delivery task to generate floor slabs (`floor_slabs`) for every enclosed room using pre-assembled plans and calibrated metrics.

## Possible Strategies
1. **Validate starting_stock**: Confirm `assembled_plan`, `east_metric`, and `west_metric` are available (already present per task instruction).
2. **Generate wall geometry**: Process wall axes through extraction, splitting, and welding to form a wall network.
3. **Derive room boundaries**: Use the wall network to trace enclosed rooms via `trace_rooms`.
4. **Fabricate floor slabs**: Execute `build_floor_slabs` using confirmed room boundaries.
5. **Finalize**: Submit via `publish` once `floor_slabs` is confirmed in inventory.

## Retrieved Lessons
- **dependency-fp03-r20** confirms that `weld_endpoints` and `trace_rooms` are required to derive `room_boundaries` when they are not in starting_stock.
- **dependency-fp03-r07** establishes that `build_floor_slabs` must follow `trace_rooms` to ensure room boundaries are defined.
- **dependency-fp03-r14** shows that wall-axis processing (extract → split → weld) is necessary when wall_network is not pre-existing.

## Execution Checklist
1. **Check wall_axes availability**:
   - If `wall_axes` is not in inventory, execute `extract_wall_axes` (costs 1 work unit).
2. **Process wall intersections**:
   - Execute `split_intersections` (costs 1 work unit) to generate `split_axes`.
3. **Form wall network**:
   - Execute `weld_endpoints` (costs 1 work unit) to produce `wall_network`.
4. **Trace enclosed rooms**:
   - Execute `trace_rooms` (costs 1 work unit) using `wall_network` to generate `room_boundaries`.
5. **Build floor slabs**:
   - Execute `build_floor_slabs` (costs 1 work unit) using `room_boundaries` as input.
6. **Verify inventory**:
   - Confirm `floor_slabs` is present in `available_outputs`.
7. **Publish deliverable**:
   - Execute `publish` (costs 0 work units) when all requirements are met.

## Cautions
- **Avoid redundant processing**: Do not re-run `calibrate_east_sheet` or `calibrate_west_sheet` (outputs already in starting_stock).
- **Work unit constraints**: Ensure 5 work units remain for processing steps (current allocation: 12 units available).
- **Inventory checks**: Confirm `assembled_plan` is used as input for wall-axis extraction (not explicitly required by tools but implied by `extract_wall_axes` description).
- **Submission timing**: `publish` must wait until `floor_slabs` is confirmed (attempting earlier will fail).

Current observations and environment feedback always override this skill.