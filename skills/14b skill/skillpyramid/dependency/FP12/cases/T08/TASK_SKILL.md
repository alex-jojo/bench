# Deliver Room Floor Slabs  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Floor Slab Delivery: Generate `floor_slabs` for enclosed rooms using room boundaries derived from wall networks.  

## Possible Strategies  
1. **Extract wall axes** to define structural lines.  
2. **Split intersections** in axes to resolve crossings.  
3. **Weld endpoints** to form connected wall networks (`wall_network`).  
4. **Trace rooms** to identify room boundaries (`room_boundaries`).  
5. **Build floor slabs** using `room_boundaries` as input.  
6. **Publish** only when `floor_slabs` is confirmed in inventory.  

## Retrieved Lessons  
- **dependency-fp12-r03**: Room boundaries (`room_boundaries`) are prerequisite for floor slab construction.  
- **dependency-fp12-r04**: Final publication requires `floor_slabs` to be explicitly constructed.  

## Execution Checklist  
1. **Confirm wall_axes**: Use `extract_wall_axes` if `wall_axes` is missing.  
2. **Resolve intersections**: Run `split_intersections` to handle crossings in axes.  
3. **Form wall network**: Execute `weld_endpoints` to join coincident endpoints into `wall_network`.  
4. **Identify room boundaries**: Use `trace_rooms` to derive `room_boundaries` from `wall_network`.  
5. **Construct floor slabs**: Call `build_floor_slabs` with `room_boundaries` as input.  
6. **Verify inventory**: Use `inspect` to confirm `floor_slabs` is present before finalizing.  
7. **Publish deliverable**: Use `publish` only when `floor_slabs` is confirmed.  

## Cautions  
- Do not repeat completed operations (e.g., `extract_wall_axes` if `wall_axes` already exists).  
- Ensure `room_boundaries` are derived from a valid `wall_network` before slab construction.  
- If `wall_network` is missing, explicitly run `weld_endpoints` after `split_intersections`.  
- Publication fails if `floor_slabs` is not explicitly generated; always verify inventory state before `publish`.  

Current observations and environment feedback always override this skill.