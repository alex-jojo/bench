

### Skill: Sequential Processing for Floor-Plan Deliverables  
**Rules:**  
1. **Door Positions** require:  
   - `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `resolve_door_positions` → `publish`.  

2. **Floor Slabs** require:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` → `publish`.  

3. **Walls with Openings** require:  
   - `trace_rooms` → `build_floor_slabs` (if not in starting stock) → `resolve_door_positions` → `cut_openings` → `publish`.  

**Applicability:**  
- **Order matters**: Steps must follow the sequence dictated by the target output.  
- **Starting Stock**: If required outputs (e.g., `floor_slabs`) are already in the starting inventory, skip redundant steps.  
- **Validation**: Ensure all required outputs (e.g., `door_positions`, `floor_slabs`, `walls_with_openings`) are present in `available_outputs` before `publish`.  

**Unresolved Cases:**  
- **R03**: Failed to deliver `complete_model` due to missing `floor_slabs` (required for `complete_model` but not built).  
- **R07**: `trace_rooms` failed, leading to rejection despite partial steps.  
- **R17**: `publish` failed despite correct steps, possibly due to missing `walls_with_openings` (though `cut_openings` was completed).  

**Key Insight**:  
The workflow depends on the target output and starting stock. Always validate `available_outputs` before `publish`, and avoid repeating steps if inputs are already present.