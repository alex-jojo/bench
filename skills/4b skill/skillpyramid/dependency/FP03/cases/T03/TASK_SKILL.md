# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using the existing wall network and assembled plan, ensuring minimal calls and valid resource usage.

## Possible Strategies
1. **Direct Execution**: Use the `build_floor_slabs` tool, as the necessary wall network (`wall_network`) and assembled plan (`assembled_plan`) are already in the starting stock.
2. **Validation Check**: Confirm that `floor_slabs` is produced after execution, as required by the task.

## Retrieved Lessons
- The `build_floor_slabs` tool directly produces the target output (`floor_slabs`) when the wall network and assembled plan are available.
- Preparatory steps (e.g., calibrating fragments, stitching, extracting axes) are already completed in the starting stock, eliminating the need for repeated processing.
- The `publish` tool must be used only when `floor_slabs` is confirmed in the inventory.

## Execution Checklist
1. **Inspect Inventory**: Verify that `wall_network` and `assembled_plan` are present in the confirmed inventory.
2. **Call Tool**: Execute `build_floor_slabs` to generate `floor_slabs`.
3. **Validate Output**: Confirm that `floor_slabs` is added to the available_outputs list.
4. **Submit**: Use `publish` to finalize the deliverable once `floor_slabs` is confirmed.

## Cautions
- Do not repeat `build_floor_slabs` if it has already been executed, as this voids the candidate.
- Ensure `wall_network` and `assembled_plan` are available before proceeding; missing inputs invalidate the step.
- Only use `publish` when all required artifacts (`floor_slabs`) are in the confirmed inventory.

Current observations and environment feedback always override this skill.