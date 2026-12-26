# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using the pre-existing wall network and split axes from the starting stock.

## Possible Strategies
1. **Input Validation**: Confirm that `wall_network` (from `weld_endpoints`) and `split_axes` (from `split_intersections`) are available in the inventory.
2. **Direct Construction**: Use the `build_floor_slabs` tool to create floor slabs directly from the validated wall network and split axes.
3. **Final Publication**: Once floor slabs are generated, use the `publish` tool to export the deliverable.

## Retrieved Lessons
- **Wall Network Dependency**: The `wall_network` (from `weld_endpoints`) is critical for defining room boundaries, as confirmed by the trajectory in `dependency-fp04-r07`.
- **Split Axes Utility**: `split_axes` (from `split_intersections`) ensures accurate axis intersections, as validated in `dependency-fp04-r16`.
- **Explicit Tool Requirement**: `build_floor_slabs` is the sole tool producing `floor_slabs`, making it mandatory for this deliverable.

## Execution Checklist
1. **Check Inventory**: Verify that `wall_network` and `split_axes` are present in the confirmed inventory.
2. **Execute Construction**: Call `build_floor_slabs` to generate `floor_slabs`.
3. **Publish Result**: Use `publish` only after confirming `floor_slabs` is in the inventory.

## Cautions
- **Dependency Check**: Ensure `wall_network` is fully connected and contains no gaps before proceeding.
- **No Redundancy**: Do not repeat `build_floor_slabs` if `floor_slabs` is already in the inventory.
- **Inventory Lock**: Once `publish` is called, the order ends and no further actions are allowed.

Current observations and environment feedback always override this skill.