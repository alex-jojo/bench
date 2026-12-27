# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using calibrated wall data and plan alignment.

## Possible Strategies
1. **Calibrate the assembled plan** using `calibrate_mosaic` to ensure alignment with metric_mosaic.
2. **Extract wall axes** (`extract_wall_axes`) to define structural framework.
3. **Split intersections** (`split_intersections`) to refine axis intersections.
4. **Weld endpoints** (`weld_endpoints`) to create coherent wall networks.
5. **Resolve door positions** (`resolve_door_positions`) using aligned wall data.

## Retrieved Lessons
- **calibrate_mosaic** is critical for aligning fragments (metric_mosaic is already available).
- **extract_wall_axes** and **split_intersections** are prerequisites for door position resolution.
- **weld_endpoints** ensures wall networks are coherent for accurate door placement.
- **resolve_door_positions** directly produces the required output `door_positions`.

## Execution Checklist
1. **Verify wall axes availability**: Use `extract_wall_axes` if `wall_axes` is missing from available_outputs.
2. **Split intersections**: Run `split_intersections` to refine axis intersections.
3. **Weld endpoints**: Execute `weld_endpoints` to create coherent wall networks.
4. **Resolve door positions**: Call `resolve_door_positions` to map openings to model coordinates.
5. **Confirm output readiness**: Ensure `door_positions` is in available_outputs.
6. **Publish result**: Use `publish` only when all artifacts (including `door_positions`) are confirmed in the inventory.

## Cautions
- Requires valid wall axis data and a calibrated plan frame.
- If `wall_axes` or `split_axes` are missing, they must be generated via `extract_wall_axes` and `split_intersections`.
- Avoid repeating completed operations (e.g., `weld_endpoints` after `wall_network` is already in inventory).
- Use `publish` only when all required outputs are confirmed in the inventory.

Current observations and environment feedback always override this skill.