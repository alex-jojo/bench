# Complete Floor and Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinate sheet calibration, wall/floor construction, and door positioning to deliver a complete architectural model, ensuring all required outputs are in the confirmed inventory and resources are managed efficiently.

## Possible Strategies
1. **Sheet Calibration**: Calibrate east and west fragments to generate metric coordinates.
2. **Plan Stitching**: Combine calibrated fragments into a unified assembled plan.
3. **Floor and Wall Construction**: Build floor slabs and extrude walls to create structural components.
4. **Axis Processing**: Extract and split wall axes to define wall networks.
5. **Door Positioning**: Resolve door openings in model coordinates.
6. **Final Validation**: Confirm all required outputs are present before publishing.

## Retrieved Lessons
- **Resource Tracking**: Monitor work units and calls to avoid over-consumption (dependency-fp10-r19).
- **Output Validation**: Ensure all required artifacts (floor_slabs, wall_solids, door_positions) are confirmed in the inventory (dependency-fp10-r14).
- **Sheet Coordination**: Calibrate east/west sheets before stitching to align fragments (dependency-fp10-r04).
- **Door Positioning**: Resolve door positions before cutting openings to ensure accurate placement (dependency-fp10-r10).

## Execution Checklist
1. **Calibrate Sheets**: 
   - Use `calibrate_east_sheet` to produce `east_metric`.
   - Use `calibrate_west_sheet` to produce `west_metric`.
2. **Stitch Sheets**: 
   - Use `stitch_sheets` to produce `assembled_plan`.
3. **Build Floor Slabs**: 
   - Use `build_floor_slabs` to produce `floor_slabs`.
4. **Extrude Walls**: 
   - Use `extrude_walls` to produce `wall_solids`.
5. **Resolve Door Positions**: 
   - Use `resolve_door_positions` to produce `door_positions`.
6. **Cut Openings**: 
   - Use `cut_openings` to produce `walls_with_openings`.
7. **Validate Inventory**: 
   - Confirm `floor_slabs`, `wall_solids`, `door_positions`, and `walls_with_openings` are in the inventory.
8. **Publish**: 
   - Use `publish` to deliver the `complete_model`.

## Cautions
- **Resource Constraints**: Track work units and calls to avoid exceeding limits (starting with 12 work units and 14 calls).
- **Sequential Dependencies**: Ensure each step’s inputs are present before executing (e.g., `calibrate_east_sheet` must succeed before `stitch_sheets`).
- **Avoid Redundancy**: Do not repeat processing steps already confirmed in the inventory (e.g., `assembled_plan` from starting stock may skip calibration if already valid).
- **Final Validation**: Only publish when all required outputs are confirmed in the inventory, including `floor_slabs` (critical for `complete_model`).

Current observations and environment feedback always override this skill.