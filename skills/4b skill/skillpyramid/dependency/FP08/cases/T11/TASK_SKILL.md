# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the assembled plan and available tools.

## Possible Strategies
1. Confirm that the `assembled_plan` is available in the inventory.
2. Execute `build_floor_slabs` to produce the required `floor_slabs`.
3. Submit the final output via `publish` once all artifacts are confirmed.

## Retrieved Lessons
- **build_floor_slabs**: Directly produces the required output `floor_slabs`.
- **trace_rooms**: Identifies room boundaries, which may be necessary if `assembled_plan` does not explicitly include room data.
- **stitch_sheets**: Used to integrate plan fragments if `assembled_plan` is incomplete.

## Execution Checklist
1. **Inspect** the current inventory to confirm `assembled_plan` is available.
2. **Call `build_floor_slabs`** to generate `floor_slabs` (no additional inputs required).
3. **Verify** that `floor_slabs` is confirmed in the inventory.
4. **Publish** the deliverable using the `publish` tool.

## Cautions
- Ensure `build_floor_slabs` has not been executed previously (single-use processing).
- If `assembled_plan` lacks room boundaries, use `trace_rooms` first to identify them.
- Only execute `publish` when all required outputs (`floor_slabs`) are confirmed.
- The `assembled_plan` in `starting_stock` may already include room data, but verify its completeness.