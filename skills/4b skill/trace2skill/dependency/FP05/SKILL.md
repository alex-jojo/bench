---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always inspect initial state and confirm inventory before proceeding. Verify available_outputs include: assembled_plan, east_metric, source_sheets, wall_axes, west_metric, wall_network, walls_with_openings before starting.

Follow this sequence: split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish. Always inspect available_outputs before publishing.

Validate inventory contains: door_positions, floor_slabs, room_boundaries, split_axes, wall_solids, wall_footprints, wall_network, walls_with_openings before publish.

Required sequence for door_positions: extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions. Confirm wall_network and wall_axes exist before building footprints. Confirm room_boundaries are present before finalizing floor slabs. Required sequence for walls_with_openings: extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings. Confirm all required artifacts (assembled_plan, walls_with_openings, floor_slabs, room_boundaries) in available_outputs before publish. DO NOT repeat completed processing. DO NOT submit until all required artifacts are confirmed in available_outputs. Use the inspect tool to verify inventory state before publish.
