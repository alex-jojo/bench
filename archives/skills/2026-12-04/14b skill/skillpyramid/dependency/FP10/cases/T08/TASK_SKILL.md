# Room Floor Slab Generation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Room Floor Slab Generation: Deliver `floor_slabs` for every enclosed room using source sheets as input.  

## Possible Strategies  
1. **Extract Wall Axes**: Use `extract_wall_axes` if `wall_axes` are not already present in the inventory.  
2. **Process Wall Geometry**: Execute `split_intersections` → `weld_endpoints` to structure walls and generate `wall_network`.  
3. **Identify Rooms**: Run `trace_rooms` to produce `room_boundaries`, which are prerequisites for `build_floor_slabs`.  
4. **Construct Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` and `wall_network` as inputs.  
5. **Verify and Submit**: Confirm `floor_slabs` are in the inventory before using `publish` to complete the task.  

## Retrieved Lessons  
- **dependency-fp10-r03**: `split_intersections` and `weld_endpoints` are mandatory for structuring walls and rooms.  
- **dependency-fp10-r11**: `trace_rooms` must be executed before `build_floor_slabs` to ensure `room_boundaries` are available.  
- **dependency-fp10-r15**: `build_floor_slabs` must be explicitly executed even if `room_boundaries` exist in the inventory.  
- **dependency-fp10-r06**: Missing `room_boundaries` will prevent `build_floor_slabs` from being executed, leading to failed publication.  

## Execution Checklist  
1. **Inspect Inventory**: Use `inspect` to confirm availability of `wall_axes`. If missing, execute `extract_wall_axes`.  
2. **Split Wall Axes**: Run `split_intersections` to generate `split_axes` (required for wall network formation).  
3. **Weld Wall Endpoints**: Execute `weld_endpoints` to produce `wall_network` (essential for room boundary identification).  
4. **Trace Enclosed Rooms**: Run `trace_rooms` to generate `room_boundaries` (critical for slab construction).  
5. **Build Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` and `wall_network` as inputs.  
6. **Verify Output**: Use `inspect` to confirm `floor_slabs` are in the inventory.  
7. **Publish Deliverable**: Execute `publish` only when `floor_slabs` are confirmed in the inventory.  

## Cautions  
- **Single-Use Processing**: Repeating or skipping any step (e.g., `split_intersections`, `weld_endpoints`) will void the candidate and end the order.  
- **Inventory Dependency**: `room_boundaries` must be explicitly generated via `trace_rooms`; they cannot be assumed from `assembled_plan` or `source_sheets`.  
- **Submission Timing**: `publish` must occur **after** `build_floor_slabs` and **only** when all required outputs (`floor_slabs`) are confirmed.  

Current observations and environment feedback always override this skill.