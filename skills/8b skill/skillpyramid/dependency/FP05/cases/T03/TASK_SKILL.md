# Deliver Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using existing wall network data and room boundary identification.

## Possible Strategies
1. Validate wall network completeness using `inspect`  
2. Trace room boundaries from wall network  
3. Generate floor slabs based on room boundaries  

## Retrieved Lessons
- **floor-plan-model-assembly**: Wall network must precede room tracing and slab construction  
- **dependency-fp05-r18**: Directly build floor slabs from traced room boundaries without requiring wall extrusion  
- **dependency-fp05-r12**: Room boundaries require wall footprints as input  

## Execution Checklist
- **Confirm wall network availability**: Use `inspect` to verify `wall_network` is in inventory  
- **Trace room boundaries**: Execute `trace_rooms` to identify `room_boundaries`  
- **Build floor slabs**: Run `build_floor_slabs` using `room_boundaries` as input  
- **Verify completion**: Ensure `floor_slabs` is in inventory before using `publish`  

## Cautions
- Requires `wall_network` to be fully formed before tracing rooms  
- Cannot proceed if `room_boundaries` are missing  
- Final submission depends on complete `floor_slabs` inventory  

Current observations and environment feedback always override this skill.