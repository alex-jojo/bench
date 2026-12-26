# Prepare Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by reusing the wall network preparation sequence and executing the required final steps for openings.

## Possible Strategies
1. Confirm `room_boundaries` and `wall_solids` are available
2. Execute `resolve_door_positions` to determine opening locations
3. Apply `cut_openings` to create openings in wall solids

## Retrieved Lessons
- **wall-network-preparation**: Split axes, weld endpoints, and trace rooms to establish foundational wall structure
- **dependency-fp07-r17**: Extrude walls to create full-height solids and resolve door positions before cutting
- **dependency-fp07-r04**: Ensure door positions are resolved before executing cutting operations

## Execution Checklist
- **Check for room_boundaries**: If missing, run `trace_rooms` on `wall_network`
- **Check for wall_solids**: If missing, run `extrude_walls` using `wall_network` or `wall_footprints`
- **Run resolve_door_positions**: Use `room_boundaries` to determine door placements
- **Execute cut_openings**: Apply to `wall_solids` with resolved door positions
- **Verify output**: Confirm `walls_with_openings` is in inventory before publishing

## Cautions
- Requires proper calibration of fragments and valid door positions
- Cannot proceed without complete wall solids
- Must validate all prerequisites before finalizing
- Work units and calls are limited - optimize operation order
- Submission only allowed when all required outputs are confirmed

Current observations and environment feedback always override this skill.