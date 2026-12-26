# Build Floor Slabs for Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using sequential processing of wall/room components, ensuring deliverables like floor_slabs are produced in a fixed order.

## Possible Strategies
1. **Extract Wall Axes** (extract_wall_axes) to define wall boundaries.
2. **Split Intersections** (split_intersections) to refine axis intersections.
3. **Weld Endpoints** (weld_endpoints) to create continuous wall networks.
4. **Build Wall Footprints** (build_wall_footprints) using wall_axes and split_axes.
5. **Trace Rooms** (trace_rooms) to define room boundaries from wall_network.
6. **Build Floor Slabs** (build_floor_slabs) using room_boundaries and wall_footprints.
7. **Publish** (publish) when all deliverables (floor_slabs) are confirmed.

## Retrieved Lessons
- **Weld Endpoints** is critical for generating `wall_network`, which is a prerequisite for `build_wall_footprints`.
- **Build Wall Footprints** depends on `wall_network` and `wall_axes` (from starting stock) to produce `wall_footprints`.
- **Trace Rooms** requires `wall_axes` and `split_axes` (from starting stock) to generate `room_boundaries`, which are inputs for **Build Floor Slabs**.
- **Build Floor Slabs** is directly tied to `room_boundaries` and `wall_footprints` (from prior steps) to produce the final output `floor_slabs`.
- **Publish** is triggered only after `floor_slabs` is confirmed in `available_outputs`.

## Execution Checklist
- **Check** if `wall_axes` and `split_axes` are available (from starting stock). If not, call `split_intersections` to generate them.
- **Check** if `wall_network` is available (from prior `weld_endpoints`). If not, call `weld_endpoints`.
- **Check** if `wall_footprints` are available (from prior `build_wall_footprints`). If not, call `build_wall_footprints`.
- **Check** if `room_boundaries` are available (from prior `trace_rooms`). If not, call `trace_rooms`.
- **Check** if `floor_slabs` are available. If not, call `build_floor_slabs`.
- **Publish** once `floor_slabs` is confirmed in `available_outputs`.

## Cautions
- **Single-use processing**: Each step can only be applied once. Do not repeat steps that have already been executed.
- **Resource constraints**: Ensure work units and calls are sufficient for all required steps. Each processing step costs one work unit.
- **Dependency order**: Subsequent steps depend on prior outputs (e.g., `cut_openings` requires `door_positions`). Do not skip steps that are prerequisites.
- **Starting stock**: `assembled_plan` and `source_sheets` are pre-calibrated and may not require additional calibration steps like `calibrate_east_sheet` or `calibrate_west_sheet`.

Current observations and environment feedback always override this skill.