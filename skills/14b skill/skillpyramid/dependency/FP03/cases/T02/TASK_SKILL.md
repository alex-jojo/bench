# Resolve Door Positions for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` artifact required for publication using pre-processed wall network and split axes data

## Possible Strategies
Directly execute `resolve_door_positions` after verifying wall_network and split_axes are available in starting_stock, then submit via `publish`

## Retrieved Lessons
- dependency-fp03-r15 confirms `resolve_door_positions` is the only producer of required `door_positions` output
- dependency-fp03-r11 establishes prerequisite workflow sequence (wall axes extraction, intersection splitting, endpoint welding)
- dependency-fp03-r16 validates wall_network and split_axes as sufficient input for door resolution

## Execution Checklist
1. Confirm `wall_network` and `split_axes` are present in starting_stock (already confirmed)
2. Execute `resolve_door_positions` to generate `door_positions` artifact
3. Verify `door_positions` appears in available_outputs
4. Use `publish` tool when `door_positions` is confirmed

## Cautions
- Do not reprocess `split_axes` or `wall_network` as they are already in starting_stock
- Avoid redundant calls to `resolve_door_positions` which would void the candidate
- Ensure `door_positions` is confirmed in inventory before attempting publication

Current observations and environment feedback always override this skill.