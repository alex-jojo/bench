# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract door positions in model coordinates (`door_positions`) from a floor plan starting with source sheets.

## Possible Strategies
Assemble the plan from source sheets, extract and process wall geometry, then resolve door positions based on scheduled openings using the `resolve_door_positions` tool directly.

## Retrieved Lessons
- **dependency-fp02-r01**: Door position resolution depends on wall network processing (requires `wall_network` from `weld_endpoints`).
- **dependency-fp02-r07**: Door positions require walls-with-openings generation, but this skill optimizes by using `resolve_door_positions` directly.
- **dependency-fp02-r17**: Floor-plan assembly requires wall-opening fabrication, but this skill focuses only on door position extraction.

## Execution Checklist
1. **Stitch source sheets** to produce `assembled_plan` (using `stitch_sheets`) if not already in starting_stock.
2. **Calibrate the plan** to ensure metric alignment (using `calibrate_mosaic`) to produce `metric_mosaic`.
3. **Extract wall axes** (using `extract_wall_axes`) to produce `wall_axes`.
4. **Split wall axes at intersections** (using `split_intersections`) to produce `split_axes`.
5. **Weld endpoints into a wall network** (using `weld_endpoints`) to produce `wall_network`.
6. **Build wall footprints** (using `build_wall_footprints`) to produce `wall_footprints`.
7. **Extrude walls into full-height solids** (using `extrude_walls`) to produce `wall_solids`.
8. **Resolve door positions** in model coordinates (using `resolve_door_positions`) to produce `door_positions`.
9. **Publish** the deliverable only when `door_positions` is confirmed in inventory.

## Cautions
- Avoid repeating completed operations (e.g., re-running `stitch_sheets` or `calibrate_mosaic`).
- Ensure `wall_network` is fully processed before resolving door positions.
- Do not skip `extrude_walls` as `resolve_door_positions` depends on `wall_solids`.
- If `assembled_plan` or `metric_mosaic` are missing, prioritize generating them before wall-axis extraction.

Current observations and environment feedback always override this skill.