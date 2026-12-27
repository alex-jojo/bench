---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow validated sequences: calibrate_west_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions. Also execute: build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings. Always verify outputs in available_outputs before publishing.

Critical checks: 'cut_openings' required for 'walls_with_openings'; 'resolve_door_positions' must be executed before 'cut_openings'. Use inspect to confirm all artifacts (e.g., wall_network, door_positions) are present in available_outputs before final actions.

Verify starting_stock contains assembled_plan, east_metric, source_sheets, west_metric. Always check available_outputs after each step to confirm required outputs (e.g., metric_mosaic, wall_network) are present before proceeding.
