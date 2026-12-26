# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with room floors, walls, and scheduled door openings using sequential processing of fragmented drawings and construction operations.

## Possible Strategies
1. Calibrate east/west fragments to create unified coordinate system
2. Stitch calibrated fragments into assembled plan
3. Create wall network from axes and intersections
4. Build wall footprints and extrude to full-height solids
5. Resolve door positions in model coordinates
6. Cut openings in wall solids to create doors
7. Trace rooms to construct floor slabs
8. Validate all required outputs before final publication

## Retrieved Lessons
- **Calibration First**: Must calibrate both fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) before stitching (`stitch_sheets`) to ensure coordinate alignment
- **Wall Network Dependency**: Requires extracting axes (`extract_wall_axes`), splitting intersections (`split_intersections`), and welding endpoints (`weld_endpoints`) to form continuous wall networks
- **Door Sequence**: Must resolve door positions (`resolve_door_positions`) before cutting openings (`cut_openings`) to produce valid `walls_with_openings`
- **Floor Prerequisite**: `build_floor_slabs` is required before publication, as missing floor slabs will invalidate the deliverable
- **Publication Validation**: Use `inspect` to confirm all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are present before calling `publish`

## Execution Checklist
- [ ] Calibrate east fragment: `calibrate_east_sheet`
- [ ] Calibrate west fragment: `calibrate_west_sheet`
- [ ] Stitch calibrated fragments: `stitch_sheets`
- [ ] Extract wall axes: `extract_wall_axes`
- [ ] Split axes at intersections: `split_intersections`
- [ ] Weld coincident endpoints: `weld_endpoints`
- [ ] Build wall footprints: `build_wall_footprints`
- [ ] Extrude walls to solids: `extrude_walls`
- [ ] Resolve door positions: `resolve_door_positions`
- [ ] Cut openings in walls: `cut_openings`
- [ ] Trace room boundaries: `trace_rooms`
- [ ] Build room floor slabs: `build_floor_slabs`
- [ ] Inspect inventory: `inspect` (confirm `floor_slabs`, `walls_with_openings`, `room_boundaries` are available)
- [ ] Publish complete model: `publish`

## Cautions
- Missing any step in the calibration sequence will create misaligned fragments
- Skipping door position resolution (`resolve_door_positions`) prevents successful opening cuts
- Floor slabs must be constructed before publication - missing `floor_slabs` will reject the deliverable
- Ensure all required outputs are present before using `publish` tool
- Resource constraints (12 work units) may limit parallel operations - prioritize critical path steps first

Current observations and environment feedback always override this skill.