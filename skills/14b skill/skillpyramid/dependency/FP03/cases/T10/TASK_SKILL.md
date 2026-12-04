# Door Position Calibration Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` by calibrating drawing fragments, stitching them into a unified plan, and resolving door positions using the calibrated model.

## Possible Strategies
1. Calibrate east and west drawing fragments using `calibrate_east_sheet` and `calibrate_west_sheet`.
2. Stitch the calibrated fragments into an assembled plan using `stitch_sheets`.
3. Resolve door positions in model coordinates using `resolve_door_positions`.

## Retrieved Lessons
- **dependency-fp03-r06**: Generate door positions by reusing the shared calibration-stitching workflow (calibrate fragments, stitch, resolve positions).
- **dependency-fp03-r11**: When `assembled_plan` is available, reuse the shared workflow to generate `room_boundaries` for resolving door positions.

## Execution Checklist
1. **Calibrate Drawing Fragments**  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to generate `east_metric` and `west_metric` from `source_sheets` in starting_stock.  
   - Confirm these outputs are in the inventory.

2. **Stitch Fragments into Unified Plan**  
   - Use `stitch_sheets` to produce `assembled_plan` from `east_metric` and `west_metric`.  
   - Confirm `assembled_plan` is in the inventory.

3. **Resolve Door Positions**  
   - Use `resolve_door_positions` to locate scheduled openings in model coordinates.  
   - Confirm `door_positions` is in the inventory.

4. **Submit Deliverable**  
   - Use `publish` only when `door_positions` is confirmed in the inventory.

## Cautions
- Ensure `source_sheets` are properly calibrated before stitching.  
- Avoid repeating calibration steps if `east_metric` and `west_metric` are already in starting_stock.  
- If `resolve_door_positions` fails, verify that `assembled_plan` is fully calibrated and contains room boundaries.  
- Do not use this skill if `door_positions` is not explicitly required as the deliverable.

Current observations and environment feedback always override this skill.