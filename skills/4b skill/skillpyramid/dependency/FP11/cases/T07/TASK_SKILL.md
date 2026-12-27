# Cut Openings Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete the work order by cutting scheduled openings in walls, ensuring all required outputs are confirmed in the inventory before publication.

## Possible Strategies
1. **Calibrate Fragments**: Align east and west sheets using fragment-specific calibrations.
2. **Assemble Drawing**: Stitch fragments into a unified plan.
3. **Extract Axes**: Process wall axes for structural alignment.
4. **Build Network**: Weld endpoints into a coherent wall network.
5. **Trace Rooms**: Identify room boundaries for floor slab construction.
6. **Construct Walls**: Build floor slabs and extrude walls to full height.
7. **Resolve Openings**: Locate door positions for precise cutting.
8. **Finalize Output**: Cut openings and publish the completed deliverable.

## Retrieved Lessons
- **dependency-fp11-r14**: Workflow requires sequential calibration, stitching, axis processing, and wall construction.
- **floor-plan-construction-pattern-workflow**: Emphasizes dependency chains and resource efficiency.
- **dependency-fp11-r10**: Validates wall construction sequence (footprints → extrusion → openings).

## Execution Checklist
1. **Calibrate East Sheet**: Use `calibrate_east_sheet` to align the east fragment.
2. **Stitch Sheets**: Use `stitch_sheets` to combine east and west fragments into an assembled plan.
3. **Extract Wall Axes**: Use `extract_wall_axes` to define wall boundaries.
4. **Split Intersections**: Use `split_intersections` to refine axis connections.
5. **Weld Endpoints**: Use `weld_endpoints` to create a wall network.
6. **Trace Rooms**: Use `trace_rooms` to identify room boundaries.
7. **Build Floor Slabs**: Use `build_floor_slabs` to create floor slabs from room boundaries.
8. **Extrude Walls**: Use `extrude_walls` to generate full-height wall solids.
9. **Resolve Door Positions**: Use `resolve_door_positions` to locate openings.
10. **Cut Openings**: Use `cut_openings` to produce `walls_with_openings`.
11. **Publish**: Use `publish` only after confirming `walls_with_openings` in the inventory.

## Cautions
- **No Repeats**: Avoid reusing completed operations (e.g., `extrude_walls`).
- **Resource Check**: Ensure sufficient work units and release candidates before calibrating unprocessed fragments.
- **Inventory Verification**: Confirm all required outputs (e.g., `wall_solids`, `door_positions`) are present before publishing.
- **Starting Stock**: Leverage `west_metric` from starting stock to minimize redundant calibrations.