# Room Floor Slab Delivery  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Deliver `floor_slabs` for every enclosed room using pre-existing wall network data and assembled plan metrics.  

## Possible Strategies  
1. Confirm `wall_network` is available in starting_stock.  
2. Use `trace_rooms` to generate `room_boundaries` from the wall network.  
3. Execute `build_floor_slabs` with `room_boundaries` as input.  
4. Submit via `publish` once `floor_slabs` is confirmed in inventory.  

## Retrieved Lessons  
- **dependency-fp03-r20**: Confirmed that `trace_rooms` must be executed after confirming `wall_network` availability to generate `room_boundaries`, which is required for `build_floor_slabs`.  
- **trace-rooms-for-room-boundaries**: Emphasized that `trace_rooms` requires a valid `wall_network` input and produces `room_boundaries` as a prerequisite for floor slab construction.  
- **dependency-fp03-r09**: Highlighted that `build_floor_slabs` must occur after room boundaries are confirmed, and submission requires verifying `floor_slabs` in inventory.  

## Execution Checklist  
- [ ] Confirm `wall_network` is present in starting_stock (already available).  
- [ ] Execute `trace_rooms` to generate `room_boundaries` (required input for `build_floor_slabs`).  
- [ ] Run `build_floor_slabs` using `room_boundaries` to produce `floor_slabs`.  
- [ ] Verify `floor_slabs` is in confirmed inventory.  
- [ ] Submit via `publish` when `floor_slabs` is confirmed.  

## Cautions  
- Do not re-run `trace_rooms` on the same `wall_network`—this voids the candidate.  
- Ensure `room_boundaries` is confirmed before invoking `build_floor_slabs`.  
- Submission via `publish` is invalid unless `floor_slabs` is explicitly in inventory.  
- Avoid redundant operations like recalibrating sheets or extruding walls, as they are not required for this deliverable.  

Current observations and environment feedback always override this skill.