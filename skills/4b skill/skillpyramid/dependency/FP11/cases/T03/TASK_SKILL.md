# Floor Plan Floor Slab Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for every enclosed room by executing the `build_floor_slabs` tool when required outputs are missing from the starting stock.

## Possible Strategies
1. **Check for Preexisting Outputs**: Verify if `floor_slabs` is already in the starting stock. If not, proceed with the required processing.
2. **Room Boundary Tracing**: If `room_boundaries` are not in the available outputs, use the `trace_rooms` tool to generate them.
3. **Execute Build Operation**: Use `build_floor_slabs` to generate the required floor slabs.
4. **Final Validation**: Confirm the presence of `floor_slabs` in the inventory before publishing.

## Retrieved Lessons
- **dependency-fp11-r02**: `build_floor_slabs` is required for the complete model deliverable. Ensure this step is included if `floor_slabs` are missing.
- **floor-plan-construction-pattern-workflow**: Follow sequential processing steps, including room tracing before wall construction.

## Execution Checklist
1. **Check Available Outputs**: Use `inspect` to verify if `floor_slabs` is present in `available_outputs`.
2. **Trace Rooms (if needed)**: If `room_boundaries` are not in `available_outputs`, call `trace_rooms` to generate them.
3. **Build Floor Slabs**: Execute `build_floor_slabs` to produce the required output.
4. **Validate Output**: Confirm `floor_slabs` is in the inventory after processing.
5. **Publish Deliverable**: Use `publish` only when all required artifacts (including `floor_slabs`) are confirmed in the inventory.

## Cautions
- **Single-Use Processing**: Ensure no prior steps (e.g., `extrude_walls`) are missing that could affect slab generation.
- **Dependency Chain**: Verify that all required tools (e.g., `trace_rooms`, `build_floor_slabs`) are executed in the correct order.
- **Inventory Reuse**: Use existing components like `assembled_plan` and `wall_network` to avoid redundant processing.
- **Publication Trigger**: Only call `publish` when all artifacts (e.g., `floor_slabs`, `walls_with_openings`) are confirmed in the inventory.

Current observations and environment feedback always override this skill.