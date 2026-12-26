# Deliver Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by calibrating fragments, assembling the plan, and cutting scheduled openings.

## Possible Strategies
1. Calibrate the east fragment to produce east_metric.
2. Stitch source_sheets and west_metric to create an assembled_plan.
3. Extract wall axes from the assembled_plan.
4. Split intersections to refine wall axes.
5. Weld endpoints to form a continuous wall network.
6. Extrude walls to generate wall_solids.
7. Resolve door positions to identify openings.
8. Cut openings in wall_solids to produce walls_with_openings.

## Retrieved Lessons
- **Calibrate east fragment**: Ensure east_metric is available for stitching.
- **Stitch sheets**: Combine source_sheets and west_metric into a unified plan.
- **Extract axes**: Define wall boundaries for accurate cutting.
- **Weld endpoints**: Create a coherent wall network.
- **Extrude walls**: Generate full-height wall solids.
- **Resolve door positions**: Locate openings for precise cutting.

## Execution Checklist
1. **Calibrate east_sheet** (if east_metric is not in starting_stock).
2. **Stitch sheets** using source_sheets and west_metric to produce assembled_plan.
3. **Extract wall_axes** from assembled_plan.
4. **Split intersections** to refine wall_axes into split_axes.
5. **Weld endpoints** to create wall_network.
6. **Extrude walls** to generate wall_solids.
7. **Resolve door_positions** to identify openings.
8. **Cut openings** in wall_solids to produce walls_with_openings.
9. **Publish** walls_with_openings when all outputs are confirmed.

## Cautions
- Ensure east_metric is available before stitching. If missing, calibrate_east_sheet first.
- Do not repeat processing steps (e.g., calibrate_west_sheet is already in starting_stock).
- Verify that all prerequisite outputs (e.g., wall_network, wall_solids) are present before cutting.
- Monitor work_units and remaining_calls to avoid exceeding limits.
- If any step fails, re-order operations or skip non-critical steps to meet deadlines.