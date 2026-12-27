---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Required Workflow Sequence
1. Always start with `weld_endpoints` to create wall network
2. Use `build_wall_footprints` with wall network
3. Run `extrude_walls` to generate full-height walls
4. Resolve door positions with `resolve_door_positions`
5. Cut openings using `cut_openings`
6. Trace rooms with `trace_rooms`
7. Finalize with `build_floor_slabs` using room boundaries

### Calibration Foundation
Start with `calibrate_mosaic` and `extract_wall_axes` to establish measurement framework. Use `split_intersections` to refine axes before `weld_endpoints`.

### Validation Check
After each operation, use `inspect` to verify output availability before proceeding. Confirm all artifacts (assembled_plan, door_positions, floor_slabs, metric_mosaic, room_boundaries, walls_with_openings, wall_solids) are in available_outputs before publishing. DO NOT repeat completed processing.

### Required Operations
1. calibrate_mosaic
2. extract_wall_axes
3. split_intersections
4. weld_endpoints
5. build_wall_footprints
6. extrude_walls
7. resolve_door_positions
8. cut_openings
9. trace_rooms
10. build_floor_slabs
11. publish

### Inventory Validation
Always check available_outputs for required artifacts (metric_mosaic, walls_with_openings, assembled_plan) before publication. Execute tools directly producing target outputs (e.g., `cut_openings` for `walls_with_openings`). Verify each step's contribution to the target deliverable through tool documentation.
