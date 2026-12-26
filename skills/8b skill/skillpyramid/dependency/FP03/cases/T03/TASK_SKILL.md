# Deliver Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using existing wall network data and room boundaries, ensuring compliance with the required deliverable.

## Possible Strategies
1. Verify prerequisite outputs (`wall_network`, `room_boundaries`) are available
2. Execute `build_floor_slabs` to generate required output
3. Validate completion before submission

## Retrieved Lessons
- **complete-architectural-model-assembly**: Floor slabs must follow wall network creation and precede final publication
- **dependency-fp03-r10**: `build_floor_slabs` is mandatory for successful delivery
- **dependency-fp03-r02**: Missing floor slabs directly causes publication rejection
- **dependency-fp03-r19**: Room boundaries are critical for defining enclosed spaces

## Execution Checklist
- [ ] **Confirm prerequisites**:  
  - `wall_network` must be present (already in starting_stock)  
  - `room_boundaries` must be generated via `trace_rooms` if missing  
- [ ] **Execute `trace_rooms`** if `room_boundaries` not in inventory  
- [ ] **Run `build_floor_slabs`** to produce `floor_slabs`  
- [ ] **Verify `floor_slabs`** is in `available_outputs` via `inspect`  
- [ ] **Publish deliverable** using `publish` tool when all requirements are met  

## Cautions
- Do not skip `trace_rooms` if `room_boundaries` are not present in starting_stock
- Ensure `wall_network` is complete before constructing floor slabs
- Avoid redundant processing of completed operations
- Publication fails if `floor_slabs` are missing from inventory

Current observations and environment feedback always override this skill.