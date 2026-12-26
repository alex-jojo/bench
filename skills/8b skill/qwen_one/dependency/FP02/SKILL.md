

### Reusable Skill: Wall and Room Model Construction Workflow

**Supported Rules and Applicability:**

1. **Wall Network Preparation**  
   - **Steps**: `split_intersections` → `weld_endpoints`  
   - **Applicability**: Required for all wall-related tasks (e.g., `walls_with_openings`, `wall_model`).  
   - **Unresolved Case**: If `wall_network` is already present in `starting_stock`, skip `split_intersections` and `weld_endpoints`.  

2. **Wall Footprint and Solid Generation**  
   - **Steps**: `build_wall_footprints` → `extrude_walls`  
   - **Applicability**: Necessary for creating walls (`wall_solids`) before cutting openings.  
   - **Counterexample**: R02 failed to publish due to missing `wall_solids`, indicating this step is critical.  

3. **Door Positioning and Openings**  
   - **Steps**: `resolve_door_positions` → `cut_openings`  
   - **Applicability**: Required for `walls_with_openings` and `complete_model`.  
   - **Unresolved Case**: R03 failed to publish because `cut_openings` was skipped, but `resolve_door_positions` was completed.  

4. **Room Boundaries and Floor Slabs**  
   - **Steps**: `trace_rooms` → `build_floor_slabs`  
   - **Applicability**: Needed for `floor_slabs` and `complete_model`.  
   - **Counterexample**: R02 attempted `build_wall_footprints` before `trace_rooms`, leading to rejection.  

5. **Final Publication**  
   - **Condition**: Ensure all required outputs (e.g., `walls_with_openings`, `floor_slabs`, `door_positions`) are in `available_outputs` before using `publish`.  
   - **Unresolved Case**: R04 and R08 failed due to missing dependencies, highlighting strict validation.  

**Unresolved Cases:**  
- **Order of Steps**: Some trajectories (e.g., R06) include `build_wall_footprints` before `extrude_walls`, while others (R02) attempt `build_wall_footprints` prematurely. The skill must infer whether `extrude_walls` is mandatory or optional based on `starting_stock`.  
- **Redundant Steps**: R03 and R07 included unnecessary steps (e.g., `build_floor_slabs` without `trace_rooms`), suggesting ambiguity in dependencies.  

**Key Takeaway:**  
This skill emphasizes sequential processing of wall preparation, door positioning, and room delineation, with strict validation of prerequisites. Success depends on aligning steps with the target output and avoiding premature or redundant operations.