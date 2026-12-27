# Resolve Door Positions in Floor Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using calibrated drawing fragments and validated wall network data.

## Possible Strategies
1. Calibrate east/west fragments if not already in starting_stock
2. Stitch fragments into a common frame if needed
3. Extract wall axes and split intersections
4. Weld endpoints into a coherent wall network
5. Use resolve_door_positions to locate openings in model coordinates
6. Confirm output in inventory before publishing

## Retrieved Lessons
- **dependency-fp09-r01**: Door positioning requires sequential calibration, stitching, and wall network preparation
- **floor-plan-modeling-sequence**: Calibration → stitching → axis extraction → intersection splitting → endpoint welding → door resolution

## Execution Checklist
1. [Check] Confirm east_metric and west_metric are available (calibrate if missing)
2. [Check] Verify assembled_plan exists (stitch if missing)
3. [Check] Ensure wall_axes are present (extract if missing)
4. [Check] Confirm split_axes exist (split intersections if needed)
5. [Check] Validate wall_network is complete (weld endpoints if required)
6. [Call] resolve_door_positions to generate door_positions
7. [Check] Confirm door_positions appears in available_outputs
8. [Call] publish when all required outputs are confirmed

## Cautions
- Only call resolve_door_positions after all prerequisite steps (calibration, stitching, axis extraction, endpoint welding)
- Avoid repeating completed calibration steps (easting/westing sheets already calibrated)
- Verify work_units and release_candidates are sufficient for all operations
- If door_positions is missing, re-examine wall network validation before retrying
- Publication is only valid when all required artifacts (door_positions, assembled_plan, etc.) are confirmed

Current observations and environment feedback always override this skill.