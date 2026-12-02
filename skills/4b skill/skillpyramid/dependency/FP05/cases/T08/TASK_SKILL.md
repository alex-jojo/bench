# Sequence-Based Floor-Plan Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room by sequentially applying wall preparation, room/door processing, and structural completion operations using available outputs.

## Possible Strategies
1. Calibrate east/west fragments if starting stock lacks assembled_plan
2. Stitch fragments into assembled_plan if needed
3. Trace room boundaries to identify enclosed spaces
4. Resolve door positions using wall axes
5. Build walls and footprints
6. Generate floor slabs as the final output
7. Publish when all artifacts are confirmed

## Retrieved Lessons
- **dependency-fp05-r09**: Must follow order of operations (extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs)
- **dependency-fp05-r18**: Requires weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs sequence
- **dependency-fp05-r07**: Floor slabs are only generated via build_floor_slabs after complete wall/room preparation

## Execution Checklist
1. **Calibrate fragments** (calibrate_east_sheet/calibrate_west_sheet) if assembled_plan is not in starting_stock
2. **Stitch sheets** (stitch_sheets) if fragments need alignment
3. **Extract wall axes** (extract_wall_axes) and **split intersections** (split_intersections) to define wall geometry
4. **Weld endpoints** (weld_endpoints) to create coherent wall network
5. **Build wall footprints** (build_wall_footprints) and **trace rooms** (trace_rooms) to identify boundaries
6. **Resolve door positions** (resolve_door_positions) using wall axes
7. **Cut openings** (cut_openings) in wall solids
8. **Extrude walls** (extrude_walls) to full height
9. **Build floor slabs** (build_floor_slabs) as final output
10. **Publish** (publish) when floor_slabs are confirmed in available_outputs

## Cautions
- Do not repeat completed operations (e.g., extrude_walls after wall_solids are already generated)
- Verify all prerequisites (wall_network, room_boundaries) are complete before building floor slabs
- Calibration tools (calibrate_east_sheet, calibrate_west_sheet) are optional if assembled_plan is already valid
- Missing intermediate outputs (e.g., wall_solids) void the candidate and end the order
- Use inspect to confirm available_outputs before publishing
- Work units decrease by 1 per operation; ensure sufficient resources for all steps