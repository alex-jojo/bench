# Room Floor Slab Generation Pipeline  

## Purpose  
Generate floor slabs for enclosed rooms by reusing a standardized wall network/room boundary processing pipeline, then producing floor slabs from room boundaries.  

## When to Use  
When starting stock includes `assembled_plan`, `wall_axes`, `wall_network`, and `split_axes`, and `floor_slabs` are required for publication. Assumes prior calibration (`east_metric`, `west_metric`) and assembly (`assembled_plan`) are complete.  

## Inputs / Expected Context  
- `assembled_plan` (from stitch_sheets)  
- `wall_axes` (from extract_wall_axes)  
- `split_axes` (from split_intersections)  
- `wall_network` (from weld_endpoints)  
- `east_metric` and `west_metric` (from calibration, assumed complete)  

## Workflow  
1. **Verify Room Boundaries**:  
   - Use `inspect` to confirm `room_boundaries` is present in the inventory.  
   - If missing, execute `trace_rooms` (requires `wall_network` and `assembled_plan`) to generate `room_boundaries`.  

2. **Build Floor Slabs**:  
   - Execute `build_floor_slabs` (requires `room_boundaries` as input) → produces `floor_slabs`.  

3. **Publish Final Output**:  
   - Confirm `floor_slabs` is in the inventory.  
   - Use `publish` to export the deliverable.  

## Retrieved Lessons  
- **wall-network-and-room-boundary-processing-pipeline**: Establishes standard processing flow from wall axes to room boundaries.  
- **dependency-fp07-r13**: Demonstrates floor slab generation workflow with pipeline reuse.  
- **dependency-fp07-r01**: Shows integration of wall network processing with floor slab construction.  

## Execution Checklist  
- [ ] Use `inspect` to confirm `room_boundaries` is in the inventory.  
- [ ] If `room_boundaries` is missing, execute `trace_rooms` (requires `wall_network` and `assembled_plan`).  
- [ ] Execute `build_floor_slabs` (requires `room_boundaries`).  
- [ ] Use `publish` when `floor_slabs` is confirmed in the inventory.  

## Cautions  
- **Avoid Redundant Processing**: Do not rerun completed operations (e.g., `split_intersections`, `weld_endpoints`) as this voids the candidate.  
- **Inventory Checks**: Always verify `room_boundaries` exists before executing `build_floor_slabs`.  
- **Resource Constraints**: Prioritize efficiency due to limited work units (`work_units=12`) and calls (`remaining_calls=14`).  

Current observations and environment feedback always override this skill.