# Door Position Resolution from Metric Sheets

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using calibrated drawing fragments, wall network analysis, and room boundary definitions.

## Possible Strategies
1. **Sheet Calibration and Assembly**: Stitch east/west metric sheets into an assembled plan using `stitch_sheets`.  
2. **Wall Network Construction**: Extract wall axes, split intersections, and weld endpoints to form a continuous wall network.  
3. **Room Boundary Identification**: Trace enclosed rooms to define spatial boundaries.  
4. **Door Position Calculation**: Resolve door positions using wall network geometry and room boundaries.  

## Retrieved Lessons
- **Dependency-fp07-r12**: `resolve_door_positions` requires `wall_network` and `room_boundaries` as prerequisites.  
- **Sequential-processing-complete-model-assembly**: Wall network formation (`extract_wall_axes`, `split_intersections`, `weld_endpoints`) must precede room tracing.  
- **Dependency-fp07-r19**: Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) ensures alignment for accurate door positioning.  

## Execution Checklist
- **Confirm Inputs**: Ensure `east_metric`, `west_metric`, and `source_sheets` are available in starting stock.  
- **Assemble Plan**: Use `stitch_sheets` to produce `assembled_plan` (required for wall network extraction).  
- **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes`.  
- **Split Intersections**: Apply `split_intersections` to create `split_axes`.  
- **Weld Endpoints**: Execute `weld_endpoints` to form `wall_network`.  
- **Trace Rooms**: Use `trace_rooms` to produce `room_boundaries`.  
- **Resolve Door Positions**: Call `resolve_door_positions` with `wall_network` and `room_boundaries` as inputs.  
- **Verify Outputs**: Confirm `door_positions` is in `available_outputs` before publishing.  
- **Submit Result**: Use `publish` to deliver `door_positions` as the final output.  

## Cautions
- **Calibration Dependency**: Missing calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) may misalign fragments, invalidating subsequent operations.  
- **Prerequisite Order**: Skipping wall network construction or room tracing will prevent successful door position resolution.  
- **Single-Use Rule**: Repeating `resolve_door_positions` after `door_positions` is already produced will void the workflow.  
- **Resource Limits**: Monitor remaining calls and work units to avoid exceeding limits during multi-step processing.  

Current observations and environment feedback always override this skill.