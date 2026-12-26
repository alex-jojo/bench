---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow this critical sequence: calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions → cut_openings → build_floor_slabs → build_wall_footprints → extrude_walls. Reuse assembled_plan and metric_mosaic from starting stock. Validate door_positions, wall_network, and floor_slabs before publishing.

Always verify required outputs exist in available_outputs before publishing. Use the specific tool that produces each required output (e.g., 'resolve_door_positions' for 'door_positions'). Avoid assuming prior steps will generate needed artifacts. Inspect starting stock first to identify available outputs.

Use `inspect` to confirm inventory before each step. Avoid repeating completed operations from starting_stock. Verify all required artifacts (e.g., floor_slabs, wall_solids, walls_with_openings, door_positions, assembled_plan) are confirmed in available_outputs before publish. Follow logical dependencies: trace_rooms → resolve_door_positions → cut_openings.

Before publishing, verify: wall_solids, walls_with_openings, door_positions, assembled_plan, and east_metric/west_metric are present in available_outputs. If any are missing, re-run their prerequisite tools. Prioritize resolving door positions (resolve_door_positions) before cutting openings (cut_openings).
