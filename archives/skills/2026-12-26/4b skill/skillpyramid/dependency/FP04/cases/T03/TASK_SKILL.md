# Deliver Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using existing wall network and plan data, ensuring compatibility with architectural constraints.

## Possible Strategies
1. **Confirm Room Boundaries**: Use `trace_rooms` to identify room boundaries if not already available in the inventory.  
2. **Validate Wall Network**: Ensure `wall_network` is fully resolved and compatible with room boundaries.  
3. **Execute Floor Slab Construction**: Apply `build_floor_slabs` to generate floor slabs using room boundaries.  
4. **Final Publication**: Use `publish` only when `floor_slabs` is confirmed in the inventory.

## Retrieved Lessons
- **dependency-fp04-r03**: Trace rooms (`trace_rooms`) to derive room boundaries before constructing floor slabs.  
- **sequential-architectural-model-construction**: Follow tool order dependencies (e.g., `trace_rooms` → `build_floor_slabs`).  
- **dependency-fp04-r16**: Ensure `wall_network` is resolved and `floor_slabs` is confirmed before publication.

## Execution Checklist
1. **Check for Room Boundaries**:  
   - If `room_boundaries` is not in `available_outputs`, execute `trace_rooms`.  
2. **Validate Wall Network**:  
   - Confirm `wall_network` is present and compatible with room boundaries.  
3. **Construct Floor Slabs**:  
   - Run `build_floor_slabs` using `room_boundaries` as input.  
4. **Publish Deliverable**:  
   - Use `publish` only when `floor_slabs` is confirmed in `available_outputs`.  

## Cautions
- **Wall Network Dependency**: Ensure `wall_network` is fully resolved before constructing floor slabs.  
- **No Redundant Calibrations**: Avoid recalibrating metrics (e.g., `calibrate_mosaic`) if `metric_mosaic` is already available.  
- **Publication Threshold**: Do not publish until all required artifacts (`floor_slabs`, `wall_solids`, etc.) are confirmed.  

Current observations and environment feedback always override this skill.