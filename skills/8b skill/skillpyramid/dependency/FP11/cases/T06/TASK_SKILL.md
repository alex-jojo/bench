# Resolve Door Positions from Assembled Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates by sequentially calibrating plan fragments, extracting spatial relationships, and resolving door placements.

## Possible Strategies
1. **Fragment Calibration**: Use existing `east_metric` and `west_metric` to stitch fragments into an assembled plan
2. **Wall Network Formation**: Extract and process wall axes to create a navigable wall network
3. **Room Boundary Identification**: Trace rooms to establish spatial relationships
4. **Door Position Resolution**: Apply calibrated spatial data to determine door coordinates

## Retrieved Lessons
- **Mandatory Calibration**: Both east and west fragments must be calibrated (`calibrate_east_sheet`, `calibrate_west_sheet`) even if metric data is present in starting_stock
- **Sequential Processing**: Wall axes extraction (`extract_wall_axes`) and intersection splitting (`split_intersections`) are prerequisites for wall network formation
- **Dependency Chain**: `resolve_door_positions` requires both `wall_network` and `room_boundaries` as inputs
- **Publication Requirement**: Final `publish` action depends on confirmed `door_positions` in inventory

## Execution Checklist
- Confirm `assembled_plan` is available (via `stitch_sheets` if missing)
- Verify `wall_axes` exists from extracted plan data
- Ensure `split_axes` is generated from axis intersections
- Confirm `wall_network` is formed by welding endpoints
- Validate `room_boundaries` from traced rooms
- Execute `resolve_door_positions` with wall network and room boundaries
- Inspect inventory to confirm `door_positions` is available
- Use `publish` tool when all required outputs are confirmed

## Cautions
- Missing any prerequisite output (e.g., `wall_network`) will invalidate the workflow
- Repeating processing steps with missing inputs will end the order
- Publication requires all structural components to be explicitly generated
- Starting_stock contains calibrated fragments but may lack assembled plan components

Current observations and environment feedback always override this skill.