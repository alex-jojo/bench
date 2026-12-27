# Floor Plan Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the assembled plan and available resources, ensuring compliance with the task's requirements and constraints.

## Possible Strategies
1. **Confirm Assembled Plan Availability**: Verify that `assembled_plan` is in the confirmed inventory, as it is pre-provided in the starting stock.
2. **Execute Floor Slab Construction**: Directly call `build_floor_slabs` to produce the required output, leveraging the pre-existing `assembled_plan` to avoid redundant calibration steps.
3. **Finalize Delivery**: Use the `publish` tool to export the completed floor slabs once all required artifacts are confirmed in the inventory.

## Retrieved Lessons
- **dependency-fp10-r03**: The dependency chain `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is critical for floor slab generation. However, since `assembled_plan` is already in starting_stock, prior steps like `trace_rooms` may be omitted if the plan is pre-configured.
- **dependency-fp10-r19**: A validated sequence of `trace_rooms → build_floor_slabs → build_wall_footprints → extrude_walls → cut_openings → publish` successfully delivers the `complete_model`. This confirms that `build_floor_slabs` is a standalone step when the necessary inputs (e.g., `room_boundaries`) are already available.

## Execution Checklist
1. **Inspect Inventory**: Use the `inspect` tool to confirm that `assembled_plan` and other required outputs (e.g., `room_boundaries`) are in the confirmed inventory.
2. **Build Floor Slabs**: Call `build_floor_slabs` to generate the floor slabs. This step is single-use and must be executed only once.
3. **Publish Results**: Use the `publish` tool to finalize the deliverable once all required artifacts (`floor_slabs`, `walls_with_openings`, etc.) are confirmed in the inventory.

## Cautions
- **No Calibration Needed**: Since `assembled_plan` is already in starting_stock, avoid using calibration tools like `calibrate_east_sheet` or `calibrate_mosaic`.
- **Avoid Redundancy**: Do not repeat processing steps (e.g., `split_intersections` or `weld_endpoints`) if they are already handled by the pre-configured `assembled_plan`.
- **Resource Constraints**: Ensure sufficient work units (12 available) are allocated for this step, as it costs 1 work unit.
- **Final Validation**: Before publishing, verify that `floor_slabs` is explicitly produced and confirmed in the inventory. The `publish` tool will only accept the deliverable if all required outputs are present.

Current observations and environment feedback always override this skill.