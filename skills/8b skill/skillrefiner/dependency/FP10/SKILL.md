workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

```
## Validated behaviors (from PASSING traces):
1. Calibration precedes all metric-dependent operations (calibrate_east_sheet → calibrate_west_sheet → calibrate_mosaic)
2. Wall network formation (weld_endpoints) is foundational for room tracing and door positioning
3. Room boundaries must be traced before floor slabs are built (trace_rooms → build_floor_slabs)
4. Door position resolution requires calibrated axes and networked walls (extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions)
5. Complete model assembly depends on sequential execution of structural components

## Critical guardrails (from FAILING traces):
1. cut_openings requires explicit validation of both wall_solids (extrude_walls) and door_positions (resolve_door_positions)
2. cut_openings must execute after extrude_walls and resolve_door_positions complete
3. All required_outputs must be explicitly verified before submission
4. No step may be skipped if it's a prerequisite for deliverable acceptance

## Dependency rules:
- resolve_door_positions must follow calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints
- cut_openings requires wall_solids (extrude_walls) and door_positions (resolve_door_positions)
- walls_with_openings is a required output for publication
- floor_slabs require room_boundaries (trace_rooms)

```