# Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using sequential processing of drawing artifacts, ensuring all prerequisites are met before final publication.

## Possible Strategies
1. Extract wall axes from source sheets to establish structural lines
2. Split axes at intersections to resolve crossings
3. Weld endpoints to form a coherent wall network
4. Trace rooms to identify enclosed spaces and their boundaries
5. Construct floor slabs based on room boundaries
6. Verify completion through inspection
7. Publish final deliverable only when all requirements are confirmed

## Retrieved Lessons
- **Mandatory Dependency**: `trace_rooms` → `room_boundaries` → `floor_slabs` (dependency-fp04-r07)
- **Sequential Processing**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` (dependency-fp04-r03)
- **Publication Requirement**: `build_floor_slabs` must precede `publish` (dependency-fp04-r04)
- **Wall Network Integrity**: `weld_endpoints` must precede `trace_rooms` (dependency-fp04-r11)

## Execution Checklist
1. **Extract Wall Axes**: Use `extract_wall_axes` to create wall axes from source sheets  
   - Input: source_sheets  
   - Output: wall_axes  

2. **Split Intersections**: Apply `split_intersections` to resolve axis crossings  
   - Input: wall_axes  
   - Output: split_axes  

3. **Weld Endpoints**: Execute `weld_endpoints` to form wall network  
   - Input: split_axes  
   - Output: wall_network  

4. **Trace Rooms**: Run `trace_rooms` to identify room boundaries  
   - Input: wall_network, source_sheets  
   - Output: room_boundaries  

5. **Build Floor Slabs**: Use `build_floor_slabs` to create floor slabs for each room  
   - Input: room_boundaries  
   - Output: floor_slabs  

6. **Final Inspection**: Call `inspect` to confirm floor_slabs exists in inventory  
   - Verifies: floor_slabs is present and valid  

7. **Publish Deliverable**: Use `publish` only when floor_slabs is confirmed  
   - Requires: floor_slabs in inventory, remaining_calls > 0  

## Cautions
- Starting_stock only contains source_sheets; ensure all processing steps are completed before publication
- Missing any prerequisite output (e.g., wall_network) will invalidate subsequent steps
- Publication fails without complete floor_slabs output (dependency-fp04-r18)
- Do not execute `build_floor_slabs` until room boundaries are confirmed
- Verify all outputs through inspection before final submission
Current observations and environment feedback always override this skill.