# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model with walls, door openings, and floor slabs from fragmented drawings and structural components.

## Possible Strategies
1. Calibrate the assembled_plan to create a metric_mosaic
2. Extract wall axes from the metric_mosaic
3. Split axes at intersections to form a wall network
4. Weld endpoints into a coherent wall network
5. Resolve door positions using the wall network
6. Cut openings in wall solids based on door positions
7. Trace rooms from the wall network
8. Build floor slabs using room boundaries
9. Publish final deliverables when all components are complete

## Retrieved Lessons
- **Floor Slabs Necessity**: `build_floor_slabs` is required to produce `floor_slabs`, which is critical for the `complete_model` deliverable (dependency-fp02-r08)
- **Sequential Processing**: Wall construction must precede door openings (`build_wall_footprints` → `extrude_walls` → `cut_openings`) (dependency-fp02-r20)
- **Dependency Hierarchy**: Room boundaries must be traced before floor slabs are built (dependency-fp02-r17)
- **Calibration Requirement**: The `metric_mosaic` must be created from `assembled_plan` before any wall processing (sequential-floor-plan-assembly)

## Execution Checklist
- [ ] **Calibrate** assembled_plan to create metric_mosaic (tool: calibrate_mosaic, input: assembled_plan)
- [ ] **Extract** wall axes from metric_mosaic (tool: extract_wall_axes, input: metric_mosaic)
- [ ] **Split** axes at intersections (tool: split_intersections, input: wall_axes)
- [ ] **Weld** endpoints into wall network (tool: weld_endpoints, input: split_axes)
- [ ] **Resolve** door positions using wall network (tool: resolve_door_positions, input: wall_network)
- [ ] **Extrude** wall footprints to create wall_solids (tool: extrude_walls, input: wall_footprints)
- [ ] **Cut** openings in walls using door positions (tool: cut_openings, input: door_positions)
- [ ] **Trace** rooms from wall network (tool: trace_rooms, input: wall_network)
- [ ] **Build** floor slabs using room boundaries (tool: build_floor_slabs, input: room_boundaries)
- [ ] **Verify** all required outputs (floor_slabs, walls_with_openings, room_boundaries, metric_mosaic) are present
- [ ] **Publish** complete_model when all artifacts are confirmed (tool: publish)

## Cautions
- Missing floor_slabs will cause publish failure (dependency-fp02-r08)
- Wall construction must precede door openings (dependency-fp02-r20)
- Room boundaries must be traced before floor slabs (dependency-fp02-r17)
- Calibration to metric_mosaic is prerequisite for all wall processing
- Final publish requires all components (walls_with_openings, floor_slabs, room_boundaries) to be present

Current observations and environment feedback always override this skill.