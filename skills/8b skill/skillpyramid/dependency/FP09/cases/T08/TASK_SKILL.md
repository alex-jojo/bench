# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `floor_slabs` for all enclosed rooms by processing fragmented drawings, forming a wall network, and constructing slabs from room boundaries.

## Possible Strategies
1. Calibrate fragmented drawings to create a unified coordinate system
2. Extract and process wall axes to form a coherent network
3. Trace enclosed rooms from the wall network
4. Build floor slabs using room boundaries

## Retrieved Lessons
- **Calibration First**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align fragmented plans (from dependency-fp09-r06)
- **Network Formation**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to create a wall network (from dependency-fp09-r11)
- **Room Tracing**: Use `trace_rooms` on the wall network to identify room boundaries (from dependency-fp09-r20)
- **Slab Construction**: Execute `build_floor_slabs` with room boundaries as input (from dependency-fp09-r03)

## Execution Checklist
- **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`  
- **Stitch Sheets**: Apply `stitch_sheets` to create `assembled_plan` from metric fragments  
- **Extract Axes**: Execute `extract_wall_axes` to derive wall structure lines  
- **Split Intersections**: Run `split_intersections` to break axes at crossings (produces `split_axes`)  
- **Weld Endpoints**: Use `weld_endpoints` to form coherent `wall_network`  
- **Process Openings**: [reuse skill: wall-openings-workflow | when: wall_network is available | provides: walls_with_openings]  
- **Trace Rooms**: Call `trace_rooms` on `wall_network` to identify `room_boundaries`  
- **Build Slabs**: Execute `build_floor_slabs` with `room_boundaries` to generate `floor_slabs`  
- **Verify Outputs**: Confirm `floor_slabs` appears in `available_outputs` before using `publish`  

## Cautions
- Requires sequential execution: missing any intermediate output (e.g., `wall_network`) will block slab construction  
- Cannot reuse `floor_slabs` if already produced in inventory  
- Work units must cover calibration (2 steps), axis processing (2 steps), and slab construction (1 step)  
- Use `inspect` after each major step to verify available_outputs and remaining resources  

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: wall-openings-workflow | when: the workflow needs wall-openings-workflow | provides: Generates walls with openings via extrusion, door positioning, and cutting]