# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room by tracing room boundaries, extruding walls, resolving door positions, and building slabs in sequence.

## Possible Strategies
1. Trace room boundaries from source sheets to identify enclosed spaces
2. Extrude walls to create solid structural components
3. Resolve door positions in wall solids to define openings
4. Build floor slabs using room boundaries and wall footprints

## Retrieved Lessons
- **dependency-fp08-r15**: Build floor slabs only after extruding walls to ensure structural components exist
- **dependency-fp08-r12**: Room boundaries must be traced before floor slabs can be constructed
- **dependency-fp08-r03**: Floor slabs are a required precondition for final publication
- **dependency-fp08-r02**: Wall network construction (extract_wall_axes → split_intersections → weld_endpoints) is foundational

## Execution Checklist
1. **Trace Rooms**  
   - Check: `source_sheets` in inventory  
   - Action: `trace_rooms` → produces `room_boundaries`  

2. **Build Wall Footprints**  
   - Check: `room_boundaries` from trace_rooms  
   - Action: `build_wall_footprints` → produces `wall_footprints`  

3. **Extrude Walls**  
   - Check: `wall_footprints` from previous step  
   - Action: `extrude_walls` → produces `wall_solids`  

4. **Resolve Door Positions**  
   - Check: `wall_solids` from extrusion  
   - Action: `resolve_door_positions` → produces `door_positions`  

5. **Cut Openings**  
   - Check: `door_positions` from resolution  
   - Action: `cut_openings` → produces `walls_with_openings`  

6. **Build Floor Slabs**  
   - Check: `room_boundaries` (from trace_rooms) and `wall_footprints` (from step 2)  
   - Action: `build_floor_slabs` → produces `floor_slabs`  

7. **Final Publication**  
   - Check: `floor_slabs` in inventory and all required outputs present  
   - Action: `publish`  

## Cautions
- Missing any prerequisite output (e.g., no `room_boundaries`) voids the candidate  
- `build_floor_slabs` must occur after wall extrusion and door resolution  
- Starting stock contains `source_sheets` but not `floor_slabs`  
- Publication fails without `floor_slabs` in inventory  

Current observations and environment feedback always override this skill.