# Wall Model with Openings Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structural-model-delivery: Generate walls with all scheduled openings cut (`walls_with_openings`) from fragmented input data.

## Possible Strategies
1. Calibrate missing fragments and assemble the plan
2. Construct wall network through axis extraction and welding
3. Derive room boundaries for footprint generation
4. Extrude walls and resolve door positions
5. Cut openings in wall solids

## Retrieved Lessons
- dependency-fp09-r12 confirms that `resolve_door_positions` must precede `cut_openings` for proper positioning
- dependency-fp09-r14 establishes the dependency chain: `split_intersections → weld_endpoints → resolve_door_positions → trace_rooms → build_wall_footprints → extrude_walls → cut_openings`
- model-assembly-structural-workflow validates the need for `assembled_plan` before wall-axis processing

## Execution Checklist
1. **Check inventory** for `assembled_plan`. If missing:
   - Calibrate east fragment (`calibrate_east_sheet`) to produce `east_metric`
   - Stitch fragments (`stitch_sheets`) with `east_metric` and `west_metric` to create `assembled_plan`

2. **Extract wall axes** (`extract_wall_axes`) from the assembled plan

3. **Split intersections** (`split_intersections`) to handle crossings/junctions

4. **Weld endpoints** (`weld_endpoints`) to form connected wall network (`wall_network`)

5. **Trace rooms** (`trace_rooms`) to generate `room_boundaries`

6. **Build wall footprints** (`build_wall_footprints`) using `room_boundaries`

7. **Extrude walls** (`extrude_walls`) to create `wall_solids`

8. **Resolve door positions** (`resolve_door_positions`) to get `door_positions`

9. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` to produce `walls_with_openings`

10. **Verify** `walls_with_openings` is in inventory before using `publish`

## Cautions
- Never repeat completed operations (e.g., re-calibrating fragments or re-stitching sheets)
- Ensure `wall_solids` are generated before cutting openings
- Validate `door_positions` are resolved before invoking `cut_openings`
- Confirm all required artifacts are in inventory before submission
- Avoid using `publish` prematurely - wait for `walls_with_openings` confirmation

Current observations and environment feedback always override this skill.