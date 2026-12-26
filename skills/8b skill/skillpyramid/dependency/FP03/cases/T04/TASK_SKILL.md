# Create Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by sequentially extruding wall networks into solids, resolving door positions using metric calibration, and cutting openings in wall solids.

## Possible Strategies
1. **Extrude Wall Network**: Convert the existing wall_network into full-height wall_solids using `extrude_walls`.
2. **Resolve Door Positions**: Use metric calibration (`east_metric`, `west_metric`) and wall geometry to determine door positions via `resolve_door_positions`.
3. **Cut Openings**: Apply resolved door positions to wall_solids to produce `walls_with_openings` via `cut_openings`.
4. **Validate and Submit**: Confirm all required outputs are available before using `publish`.

## Retrieved Lessons
- **Sequential Dependency**: `extrude_walls` must precede `resolve_door_positions`, which in turn must precede `cut_openings` (from `dependency-fp03-r09`).
- **Metric Calibration**: Door position resolution requires calibrated fragments (`east_metric`, `west_metric`) and wall geometry (from `dependency-fp03-r11`).
- **Critical Path**: Wall network preparation and extrusion are foundational for subsequent steps (from `dependency-fp03-r19`).

## Execution Checklist
- **Step 1: Extrude Walls**  
  - Input: `wall_network`  
  - Action: `extrude_walls`  
  - Output: `wall_solids`  
  - Verify: `wall_solids` is in `available_outputs`  

- **Step 2: Resolve Door Positions**  
  - Input: `wall_solids`, `east_metric`, `west_metric`  
  - Action: `resolve_door_positions`  
  - Output: `door_positions`  
  - Verify: `door_positions` is in `available_outputs`  

- **Step 3: Cut Openings**  
  - Input: `wall_solids`, `door_positions`  
  - Action: `cut_openings`  
  - Output: `walls_with_openings`  
  - Verify: `walls_with_openings` is in `available_outputs`  

- **Step 4: Submit**  
  - Action: `publish`  
  - Condition: `walls_with_openings` is confirmed in `available_outputs`  

## Cautions
- **Resource Limits**: `extrude_walls`, `resolve_door_positions`, and `cut_openings` each consume 1 work unit. Ensure remaining_work_units ≥ 3 before starting.
- **Dependency Chain**: Missing any intermediate output (e.g., `wall_solids`) voids the candidate. Reuse only confirmed outputs from `available_outputs`.
- **Metric Calibration**: Door position resolution depends on calibrated fragments (`east_metric`, `west_metric`). Skip `resolve_door_positions` only if openings are explicitly defined elsewhere.
- **Submission Validation**: `publish` succeeds only if `walls_with_openings` is present. Never submit prematurely.

Current observations and environment feedback always override this skill.