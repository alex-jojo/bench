# Sequential Wall/Door Modeling Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform sequential architectural model assembly with door integration, leveraging starting_stock's assembled_plan and required resources to generate a complete_model.

## Possible Strategies
1. Use starting_stock's assembled_plan as a baseline for calibration.
2. Process walls in sequence: extrude walls → trace rooms → resolve door positions → cut openings.
3. Apply calibration steps (calibrate_mosaic, stitch_sheets) if publication fails.
4. Verify all required outputs are in inventory before publishing.

## Retrieved Lessons
- Sequential-wall-door-processing workflow: Ensure steps are executed in order (extrude_walls → trace_rooms → resolve_door_positions → cut_openings).
- dependency-fp04-r04: If publish fails, check for missing calibration (calibrate_mosaic) or alignment (stitch_sheets).
- dependency-fp04-r05: Trace_rooms and resolve_door_positions are prerequisites for cut_openings.

## Execution Checklist
1. **Inspect** current inventory to confirm available_outputs and remaining resources.
2. **Build floor slabs** (build_floor_slabs) using starting_stock's assembled_plan.
3. **Extrude walls** (extrude_walls) to generate wall_solids.
4. **Trace rooms** (trace_rooms) to identify room_boundaries.
5. **Resolve door positions** (resolve_door_positions) to map door openings.
6. **Cut openings** (cut_openings) to modify walls into walls_with_openings.
7. **Calibrate mosaic** (calibrate_mosaic) to align assembled_plan with walls_with_openings.
8. **Stitch sheets** (stitch_sheets) if assembled_plan and walls_with_openings are misaligned.
9. **Publish** (publish) only when all required outputs (floor_slabs, wall_solids, door_positions, walls_with_openings, metric_mosaic) are confirmed in inventory.

## Cautions
- Do not repeat completed processing (e.g., extrude_walls already ran).
- Ensure all inputs are available before executing each step (e.g., wall_solids required for cut_openings).
- If publish fails, prioritize calibrate_mosaic or stitch_sheets to resolve alignment issues.
- Use starting_stock's assembled_plan to minimize redundant calibration steps.
- Verify that door_positions align with wall_solids before cutting openings.
- Inspect after each step to confirm outputs are in inventory before proceeding.