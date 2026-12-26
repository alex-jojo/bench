# Construct-Complete-Floor-Plan-Model  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Model assembly for deliverables requiring both room floors (`floor_slabs`) and walls with scheduled door openings (`walls_with_openings`).  

## Possible Strategies  
1. Reuse pre-processed `room_boundaries` and `wall_footprints` from starting_stock.  
2. Generate `floor_slabs` using `build_floor_slabs`.  
3. Generate `wall_solids` via `extrude_walls` from `wall_footprints`.  
4. Cut openings in `wall_solids` using `cut_openings` and pre-existing `door_positions`.  
5. Confirm both `floor_slabs` and `walls_with_openings` are in inventory before publishing.  

## Retrieved Lessons  
- **dependency-fp03-r09**: Confirms `cut_openings` depends on `wall_solids` and `door_positions`.  
- **dependency-fp03-r19**: Highlights `floor_slabs` and `walls_with_openings` as mandatory for `publish`.  
- **dependency-fp03-r17**: Validates `cut_openings` must follow `extrude_walls`.  

## Execution Checklist  
1. **Check for floor_slabs**: If not in inventory, execute `build_floor_slabs` (requires `room_boundaries` from starting_stock).  
2. **Generate wall_solids**: Run `extrude_walls` using `wall_footprints` (from starting_stock).  
3. **Cut openings**: Execute `cut_openings` with `wall_solids` (from step 2) and `door_positions` (from starting_stock).  
4. **Verify inventory**: Ensure `floor_slabs` and `walls_with_openings` are confirmed.  
5. **Publish**: Use `publish` only when both required outputs are present.  

## Cautions  
- Do not re-run `extrude_walls` or `cut_openings` (single-use operations).  
- Ensure `door_positions` are valid before `cut_openings` (already present in starting_stock).  
- If `room_boundaries` are missing, trace rooms via `trace_rooms` before `build_floor_slabs`.  

Current observations and environment feedback always override this skill.