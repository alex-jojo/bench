# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `floor_slabs` for all enclosed rooms by leveraging an existing wall network to trace room boundaries and construct slabs.

## Possible Strategies
1. Use the pre-existing `wall_network` to trace room boundaries.
2. Build floor slabs directly from the traced room boundaries.
3. Validate outputs at each step to ensure completeness.

## Retrieved Lessons
- **dependency-fp09-r11**: Wall network preparation (splitting, welding) and room tracing are foundational for slab construction.
- **dependency-fp09-r06**: Calibrated drawings and wall network alignment are prerequisites for room boundary identification.
- **dependency-fp09-r20**: Direct use of `wall_network` eliminates redundant calibration steps when inputs are already available.

## Execution Checklist
- **Confirm `wall_network` is in `available_outputs`** (inspect inventory).  
- **Trace rooms** using `trace_rooms` on `wall_network` to produce `room_boundaries`.  
- **Build floor slabs** with `build_floor_slabs` using `room_boundaries` as input.  
- **Verify `floor_slabs` appears in `available_outputs`** before finalizing.  
- **Publish** `floor_slabs` using the `publish` tool once confirmed.

## Cautions
- Requires valid `wall_network` input; fails if room boundaries cannot be resolved.  
- Cannot reuse `floor_slabs` if already present in inventory.  
- Work units: 2 (trace_rooms + build_floor_slabs). Remaining calls: 12.  
- Ensure `room_boundaries` is generated before slab construction to avoid missing prerequisites.  

Current observations and environment feedback always override this skill.