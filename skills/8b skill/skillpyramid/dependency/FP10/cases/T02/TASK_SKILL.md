# Resolve Door Positions from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve `door_positions` by leveraging pre-existing wall network and split axes to determine door locations in model coordinates.

## Possible Strategies
1. Verify availability of `wall_network` and `split_axes` from starting stock
2. Execute `resolve_door_positions` with required inputs
3. Confirm `door_positions` output meets delivery requirements

## Retrieved Lessons
- **dependency-fp10-r07**: Resolving door positions requires explicit tool invocation with reused extrusion workflow
- **dependency-fp10-r01**: Wall network integration with extrusion and cutting sequence for door positioning
- **dependency-fp10-r10**: Model assembly sequence with reused wall operations for coordinate alignment

## Execution Checklist
- **Confirm Inputs**: Ensure `wall_network` and `split_axes` are available in inventory
- **Execute Tool**: Use `resolve_door_positions` to generate door positions
- **Verify Output**: Check `door_positions` appears in `available_outputs`
- **Submit Result**: Use `publish` when all required outputs are confirmed

## Cautions
- Ensure `wall_network` and `split_axes` are available before tool invocation
- Avoid redundant processing of completed operations
- Do not repeat `resolve_door_positions` once completed

Current observations and environment feedback always override this skill.