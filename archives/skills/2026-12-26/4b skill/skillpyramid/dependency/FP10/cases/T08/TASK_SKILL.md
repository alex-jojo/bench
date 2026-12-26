# Floor-Plan Floor-Slab Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for every enclosed room by sequentially processing architectural elements, ensuring all required outputs are confirmed in the inventory.

## Possible Strategies
1. **Calibrate Fragments**: Begin by calibrating east and west sheets to align fragments.  
2. **Assemble Plan**: Stitch fragments into a unified plan using `stitch_sheets`.  
3. **Trace Rooms**: Use `trace_rooms` to identify room boundaries.  
4. **Prepare Walls**: Extract wall axes (`extract_wall_axes`), weld endpoints (`weld_endpoints`), and extrude walls (`extrude_walls`).  
5. **Resolve Openings**: Apply `resolve_door_positions` to locate door openings.  
6. **Build Slabs**: Execute `build_floor_slabs` to generate floor slabs tied to room boundaries.  
7. **Publish**: Confirm all outputs (`floor_slabs`, `wall_solids`, etc.) before using `publish`.

## Retrieved Lessons
- **Sequential Workflow**: Follow the hierarchy of wall axes → wall network → room boundaries → floor slabs.  
- **Resource Management**: Monitor work units and ensure no steps are repeated.  
- **Room Processing**: `trace_rooms` and `weld_endpoints` are critical for enabling `build_floor_slabs`.  

## Execution Checklist
- **Calibrate Fragments**:  
  - Use `calibrate_east_sheet` and `calibrate_west_sheet` to align east/west fragments.  
- **Assemble Plan**:  
  - Run `stitch_sheets` to register fragments in a common frame.  
- **Trace Rooms**:  
  - Execute `trace_rooms` to generate `room_boundaries`.  
- **Prepare Walls**:  
  - Use `extract_wall_axes` and `split_intersections` to define wall axes.  
  - Apply `weld_endpoints` to create a connected wall network.  
  - Extrude walls via `extrude_walls` to generate `wall_solids`.  
- **Resolve Openings**:  
  - Run `resolve_door_positions` to locate door openings.  
- **Build Slabs**:  
  - Use `build_floor_slabs` to create floor slabs based on `room_boundaries`.  
- **Publish**:  
  - Confirm `floor_slabs` and all other required outputs are in `available_outputs` before calling `publish`.  

## Cautions
- **Single-Use Processing**: Do not repeat steps like `build_floor_slabs` once completed.  
- **Input Availability**: Ensure `room_boundaries`, `wall_network`, and `wall_solids` are confirmed before proceeding.  
- **Work Unit Limits**: Track work units to avoid exceeding the allocated 12.  
- **Missing Outputs**: Missing `door_positions` or `floor_slabs` voids the candidate and prevents `publish`.  
- **Order Dependency**: Steps must follow the hierarchy (e.g., `trace_rooms` before `build_floor_slabs`).  

Current observations and environment feedback always override this skill.