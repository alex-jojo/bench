

### Reusable Skill: Floor-Plan Processing Pipeline

**Supported Rules:**  
1. **Calibration and Assembly**:  
   - **Rule**: If `east_metric` or `west_metric` are missing, calibrate the respective sheets first.  
   - **Applicability**: Required for `assembled_plan` (via `stitch_sheets`).  
   - **Counterexample**: R08 failed when `calibrate_east_sheet` was skipped due to incomplete starting stock.  

2. **Wall Network Construction**:  
   - **Rule**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a coherent wall network.  
   - **Applicability**: Mandatory for room boundary detection (`trace_rooms`).  
   - **Counterexample**: R011 failed due to premature `resolve_door_positions` without a valid wall network.  

3. **Room Boundary Identification**:  
   - **Rule**: Trace rooms (`trace_rooms`) after wall network construction to generate `room_boundaries`.  
   - **Applicability**: Required for floor slab creation (`build_floor_slabs`) and door position resolution.  
   - **Counterexample**: R015 failed to publish due to missing `room_boundaries` from skipped `trace_rooms`.  

4. **Target-Specific Branching**:  
   - **Rule**:  
     - For **floor slabs**: Use `build_floor_slabs` after `trace_rooms`.  
     - For **walls with openings**: Build wall footprints (`build_wall_footprints`), extrude walls (`extrude_walls`), resolve door positions (`resolve_door_positions`), and cut openings (`cut_openings`).  
     - For **door positions**: Resolve positions after wall network and room boundaries are established.  
   - **Applicability**: Depends on the `required_output` (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`).  
   - **Counterexample**: R02 failed publication because `walls_with_openings` was missing `door_positions`.  

5. **Final Validation**:  
   - **Rule**: Use `publish` only when all required outputs (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`) are present.  
   - **Applicability**: Ensures submission only after complete processing.  
   - **Counterexample**: R04 rejected publication due to missing `walls_with_openings`.  

**Unresolved Cases**:  
- **Variation in Starting Stock**: Trajectories like R08 and R11 failed due to incomplete initial inputs (e.g., missing `east_metric`). The skill assumes starting stock completeness unless explicitly stated.  
- **Order of Operations**: Conflicting paths exist (e.g., R02 vs. R05) for wall extrusion vs. door resolution. The skill prioritizes `build_wall_footprints` and `extrude_walls` for walls_with_openings but leaves door resolution as a separate branch.  

**Skill Summary**:  
This skill outlines a modular pipeline for floor-plan processing, emphasizing calibration, wall network construction, room tracing, and target-specific workflows. It accounts for common failures by enforcing sequential dependencies and validating outputs before submission. Unresolved variations (e.g., starting stock gaps) require case-specific adjustments.