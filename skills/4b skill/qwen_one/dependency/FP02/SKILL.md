

**Skill: Required Output Generation via Tool Sequencing**  
**Rules:**  
1. **`door_positions`**:  
   - **Sequence**: `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `publish`.  
   - **Applicability**: Required when `door_positions` is the target.  
   - **Counterexample**: R02 failed because `resolve_door_positions` was not called after necessary steps.  

2. **`floor_slabs`**:  
   - **Sequence**: `trace_rooms` → `build_floor_slabs` → `publish`.  
   - **Applicability**: Required when `floor_slabs` is the target.  
   - **Counterexample**: R03 failed because `build_floor_slabs` was not called.  

3. **`walls_with_openings`**:  
   - **Sequence**: `extrude_walls` → `cut_openings` → `publish`.  
   - **Applicability**: Required when `walls_with_openings` is the target.  
   - **Counterexample**: R07 failed because `cut_openings` was not called.  

**Unresolved Cases**:  
- **`complete_model`**: Requires combining `floor_slabs` and `walls_with_openings`, but no explicit rule exists for this composite target.  
- **`assembled_plan`**: May require `stitch_sheets` or `calibrate_mosaic`, but no trajectory explicitly defines this.  

**Preserved Alternatives**:  
- Some trajectories (e.g., R06, R14) include intermediate steps (e.g., `build_wall_footprints`) but prioritize the required tool for the target.  
- `calibrate_mosaic` is optional in some cases (e.g., R05) if inputs are already present.  

**Key Insight**: Always call the tool directly producing the required output after validating prerequisite steps (e.g., `trace_rooms` for `build_floor_slabs`). Failing to do so results in task failure.