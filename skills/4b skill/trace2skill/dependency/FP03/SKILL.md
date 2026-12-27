---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. **Mandatory Calibration**: Always call `calibrate_mosaic` to produce `metric_mosaic` before publication. Use `stitch_sheets` to create `assembled_plan` from east/west fragments.
2. **Single-Use Rule**: Never reuse processing tools from `episode_completed_operations`.
3. **Output Verification**: Confirm all required outputs (e.g., `metric_mosaic`, `assembled_plan`) are explicitly produced.
4. **Critical Step Check**: Before submission, verify that `calibrate_mosaic` and `stitch_sheets` have been executed in the correct order.

### Critical workflow sequence
1. Run `weld_endpoints` to create wall_network
2. Use `trace_rooms` to generate room_boundaries
3. Execute `build_floor_slabs` requiring room_boundaries

### Wall structure sequence
1. Run `build_wall_footprints` to create wall_footprints
2. Run `extrude_walls` to produce wall_solids
3. Run `resolve_door_positions` to generate door_positions
4. Run `cut_openings` to create walls_with_openings

### Output verification
Confirm all required outputs (wall_network, room_boundaries, floor_slabs, wall_footprints, wall_solids, door_positions, walls_with_openings) are present in available_outputs before publication.

DO NOT submit until all required outputs (floor_slabs, wall_solids, walls_with_openings, wall_network, assembled_plan, east_metric, west_metric, metric_mosaic) are confirmed in available_outputs. Always use `inspect` to verify available_outputs before publishing. Ensure `resolve_door_positions` is executed before `publish` when `door_positions` is required.
