# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural modeling to deliver `complete_model` containing `floor_slabs` and `walls_with_openings` from calibrated drawing fragments.

## Possible Strategies
Combine calibrated drawing fragments, extract and process wall networks, construct floors/walls with openings, then finalize the model using the sequence:
1. Calibrate west fragment
2. Stitch fragments into unified plan
3. Calibrate unified plan
4. Process wall axes into network
5. Extrude walls and cut openings
6. Trace rooms and build floors
7. Finalize with publication

## Retrieved Lessons
- **dependency-fp05-r09** confirms the critical sequence: wall-network-preparation → extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish
- **dependency-fp05-r03** emphasizes that `floor_slabs` must be generated before final publication
- **dependency-fp05-r10** validates the wall extrusion and opening-cutting workflow requiring confirmed `wall_network`

## Execution Checklist
1. **Calibrate west fragment** using `calibrate_west_sheet` (if west_metric not in starting_stock)
2. **Stitch fragments** with `stitch_sheets` (requires east_metric + west_metric)
3. **Calibrate unified plan** with `calibrate_mosaic`
4. **Extract wall geometry** via:
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` (produces wall_network)
5. **Build wall footprints** with `build_wall_footprints`
6. **Extrude walls** using `extrude_walls` (produces wall_solids)
7. **Resolve door positions** with `resolve_door_positions` (produces door_positions)
8. **Cut openings** in wall_solids using `cut_openings` (produces walls_with_openings)
9. **Trace rooms** with `trace_rooms` (requires walls_with_openings)
10. **Build floor slabs** with `build_floor_slabs` (requires room_boundaries)
11. **Publish** only when all required artifacts (`floor_slabs`, `walls_with_openings`) are confirmed in available_outputs

## Cautions
- Ensure `west_metric` is generated before stitching fragments
- Resolve `door_positions` before executing `cut_openings` (single-use operation)
- Avoid reusing completed operations (voids candidate)
- Verify `wall_network` is confirmed before extruding walls
- Resource constraints: 12 work units available (each processing step consumes 1)
- Starting_stock contains `east_metric` and `source_sheets` (assume source_sheets = west fragment)

Current observations and environment feedback always override this skill.