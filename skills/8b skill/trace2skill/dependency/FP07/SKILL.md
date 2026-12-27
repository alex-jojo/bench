---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always inspect inventory before publishing. Verify critical artifacts (floor_slabs, walls_with_openings, door_positions) exist. Follow strict processing sequences: build_floor_slabs ← extrude_walls ← cut_openings ← resolve_door_positions. Trace deliverable requirements backward to ensure complete processing chains. Critical workflow patterns:
- Wall network: split_intersections → weld_endpoints → wall_network
- Wall footprints: wall_network → build_wall_footprints
- Room-based slabs: trace_rooms → room_boundaries → build_floor_slabs
- Door openings: resolve_door_positions → cut_openings
- Calibration: stitch_sheets (east/west metrics) → extract_wall_axes → split_intersections
- Resource efficiency: complete publish with ≥7 work units remaining (max 14 calls). Never exceed call limits.

Failure warning: Do not call publish until inventory confirms all outputs from the critical sequence are present. Always verify required inputs for tools are present in confirmed inventory (e.g., cut_openings requires wall_solids and door_positions). Reuse existing inventory items; reprocessing is prohibited.


## Learning objective

## Dependency verification workflow
1. Check inventory for required inputs (assembled_plan, east_metric, wall_axes, wall_network, wall_solids)
2. Execute missing foundational steps: split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → resolve_door_positions → cut_openings → build_floor_slabs
3. Confirm output chains are complete before proceeding
4. Validate work units and calls remain sufficient after each step
5. Final check: floor_slabs must be in inventory for publish