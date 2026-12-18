# Deliver Floor Slabs for Enclosed Rooms  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate floor_slabs for every enclosed room using spatial data from the assembled plan and publish the deliverable.  

## Possible Strategies  
1. Use `trace_rooms` on `assembled_plan` to identify room boundaries.  
2. Apply `build_floor_slabs` to create floor slabs based on room boundaries.  
3. Validate outputs and submit using `publish`.  

## Retrieved Lessons  
- **resolve-door-positions-cut-openings-workflow**: Demonstrates sequential processing of spatial data (e.g., using plan data to derive outputs like walls_with_openings). This informs the need to trace rooms before constructing slabs.  

## Execution Checklist  
1. **Confirm prerequisites**:  
   - `assembled_plan` must be in `available_outputs` (provided in starting stock).  
   - No prior `floor_slabs` in inventory (to avoid duplication).  
2. **Trace room boundaries**:  
   - Execute `trace_rooms` with `assembled_plan` as input.  
   - Verify `room_boundaries` appears in `available_outputs`.  
3. **Build floor slabs**:  
   - Run `build_floor_slabs` using `room_boundaries` (implicit input via inventory).  
   - Confirm `floor_slabs` is generated.  
4. **Final validation**:  
   - Use `inspect` to ensure `floor_slabs` is in `available_outputs`.  
   - Check remaining work units (≥1 for submission).  
5. **Submit deliverable**:  
   - Execute `publish` to export `floor_slabs` and end the work order.  

## Cautions  
- **No room boundaries**: Cannot proceed without `room_boundaries` from `trace_rooms`.  
- **Duplicate floor slabs**: Avoid reusing `build_floor_slabs` if `floor_slabs` already exists.  
- **Work unit limits**: Ensure sufficient work units (12 available; `trace_rooms`, `build_floor_slabs`, and `publish` consume 3 total).  
- **Order dependency**: `trace_rooms` must complete before `build_floor_slabs`.  

Current observations and environment feedback always override this skill.