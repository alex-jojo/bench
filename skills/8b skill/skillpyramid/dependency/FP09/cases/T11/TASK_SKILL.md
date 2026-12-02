# Trace Rooms and Build Floor Slabs Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `floor_slabs` for every enclosed room by tracing room boundaries from an assembled plan and constructing slabs using calibrated metric data.

## Possible Strategies
1. Use existing `assembled_plan` to extract wall axes and build a coherent wall network.
2. Trace room boundaries from the wall network to identify enclosed spaces.
3. Construct floor slabs directly from the room boundaries using available work units.

## Retrieved Lessons
- **Wall Network Formation**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) are required to create a coherent `wall_network` for room tracing.
- **Room Boundary Tracing**: `trace_rooms` produces `room_boundaries`, which directly enables `build_floor_slabs` to generate the final deliverable.
- **Calibration and Assembly**: The `assembled_plan` (from `stitch_sheets`) provides a unified coordinate system for subsequent operations, eliminating redundant calibration steps.

## Execution Checklist
1. **Confirm Inputs**: Ensure `assembled_plan` is in `available_outputs` (already provided in starting_stock).  
2. **Extract Wall Axes**: Use `extract_wall_axes` on `assembled_plan` to derive wall structure lines.  
3. **Split Intersections**: Execute `split_intersections` to break axes at crossings, producing `split_axes`.  
4. **Weld Endpoints**: Apply `weld_endpoints` to join coincident endpoints, forming a coherent `wall_network`.  
5. **Trace Rooms**: Call `trace_rooms` on the `wall_network` to identify `room_boundaries`.  
6. **Build Floor Slabs**: Use `build_floor_slabs` on `room_boundaries` to generate `floor_slabs`.  
7. **Verify Outputs**: Confirm `floor_slabs` appears in `available_outputs` before using `publish`.  

## Cautions
- **No Repeats**: Cannot reuse completed processing (e.g., `stitch_sheets` is skipped since `assembled_plan` is already present).  
- **Work Unit Limits**: Ensure sufficient work units (12 available) for axis extraction, splitting, welding, tracing, and slab construction.  
- **Dependency Checks**: Validate `wall_network` exists before `trace_rooms`, and `room_boundaries` before `build_floor_slabs`.  
- **Submission**: Use `publish` only when `floor_slabs` is confirmed in the inventory and `remaining_calls` > 0.  

Current observations and environment feedback always override this skill.