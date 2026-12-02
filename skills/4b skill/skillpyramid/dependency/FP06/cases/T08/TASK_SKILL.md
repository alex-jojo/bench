# Deliver Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room by calibrating drawing fragments, stitching them into a unified plan, tracing room boundaries, and applying structural processing.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align the east and west fragments.  
2. **Stitch Plan**: Apply `stitch_sheets` to combine the calibrated fragments into a unified plan.  
3. **Trace Rooms**: Use `trace_rooms` to identify enclosed spaces and their boundaries.  
4. **Build Slabs**: Execute `build_floor_slabs` to generate floor slabs based on room boundaries.  

## Retrieved Lessons
- **complete-model-construction**: Sequential calibration and stitching are critical for unified plan alignment.  
- **dependency-fp06-r03**: `build_floor_slabs` is essential for delivering floor slabs for every room.  
- **dependency-fp06-r02**: Tracing room boundaries (`trace_rooms`) is a prerequisite for generating floor slabs.  

## Execution Checklist
- **Calibrate East Sheet**: Run `calibrate_east_sheet` to align the east fragment.  
- **Calibrate West Sheet**: Run `calibrate_west_sheet` to align the west fragment.  
- **Stitch Sheets**: Use `stitch_sheets` to combine the calibrated fragments into an assembled plan.  
- **Trace Rooms**: Execute `trace_rooms` to identify room boundaries.  
- **Build Floor Slabs**: Run `build_floor_slabs` to generate floor slabs for all enclosed rooms.  

## Cautions
- Ensure all calibrations and stitching are completed before building slabs.  
- Avoid reusing already completed processing steps to prevent voiding the candidate.  
- Verify that `floor_slabs` is confirmed in the inventory before using `publish`.  
- If `trace_rooms` fails, revisit wall axis extraction (`extract_wall_axes`) or intersection splitting (`split_intersections`).  

Current observations and environment feedback always override this skill.