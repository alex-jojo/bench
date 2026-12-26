# Deliver Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinate architectural modeling workflows to generate walls_with_openings by calibrating fragments, assembling into a unified plan, and cutting scheduled openings.

## Possible Strategies
1. **Calibrate East Fragment**: Use `calibrate_east_sheet` to prepare the east fragment for assembly.  
2. **Assemble Sheets**: Stitch east and west metrics into a unified plan using `stitch_sheets`.  
3. **Extrude Walls**: Generate full-height wall solids from the assembled plan via `extrude_walls`.  
4. **Cut Openings**: Use `cut_openings` to create scheduled openings in the wall solids.  
5. **Publish**: Confirm all required artifacts (`walls_with_openings`) are in inventory before finalizing.

## Retrieved Lessons
- **Calibration Order**: Prioritize calibrating the east fragment (`calibrate_east_sheet`) to align with the west metric (`west_metric`).  
- **Assembly Flow**: Use `stitch_sheets` to combine calibrated fragments into a unified plan before extrusion.  
- **Resource Efficiency**: Avoid redundant steps (e.g., re-calibrating west fragment if already calibrated).  

## Execution Checklist
- **Check**: `source_sheets` and `west_metric` are available.  
- **Action**: `calibrate_east_sheet` (requires `source_sheets`) → produces `east_metric`.  
- **Check**: `east_metric` and `west_metric` are available.  
- **Action**: `stitch_sheets` (requires `east_metric`, `west_metric`) → produces `assembled_plan`.  
- **Check**: `assembled_plan` is available.  
- **Action**: `extrude_walls` (requires `assembled_plan`) → produces `wall_solids`.  
- **Check**: `wall_solids` is available.  
- **Action**: `cut_openings` (requires `wall_solids`) → produces `walls_with_openings`.  
- **Check**: `walls_with_openings` is in `available_outputs`.  
- **Action**: `publish` (requires `walls_with_openings`) → ends the work order.  

## Cautions
- **Redundancy**: Do not reprocess already completed steps (e.g., `calibrate_west_sheet` is skipped if `west_metric` is already in inventory).  
- **Resource Limits**: Monitor `work_units` and `remaining_calls` to avoid exceeding constraints.  
- **Order Dependency**: `stitch_sheets` must occur before `extrude_walls` to ensure alignment.  
- **Failure Handling**: If `cut_openings` fails, revert to `extrude_walls` and re-verify inputs before retrying.  

Current observations and environment feedback always override this skill.