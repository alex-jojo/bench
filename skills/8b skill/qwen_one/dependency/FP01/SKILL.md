

### Skill: Floor-Plan Processing Pipeline  
**Supported Rules**:  
1. **Calibrate Sheets**:  
   - If starting stock lacks `east_metric` or `west_metric`, calibrate the missing sheet(s) first.  
   - **Applicability**: Required for `assembled_plan` (via `stitch_sheets`).  
   - **Counterexample**: R07 failed to calibrate `east_metric` before stitching, leading to incomplete axes.  

2. **Stitch Sheets**:  
   - Always perform after calibrating both sheets to create `assembled_plan`.  
   - **Applicability**: Prerequisite for wall axis extraction.  
   - **Counterexample**: R04 skipped stitching, leading to missing `assembled_plan` for door resolution.  

3. **Extract and Split Wall Axes**:  
   - Extract wall axes (`extract_wall_axes`) and split intersections (`split_intersections`) to prepare for endpoint welding.  
   - **Applicability**: Required for all wall-related tasks (floors, openings).  
   - **Counterexample**: R03 skipped splitting, causing misaligned wall networks.  

4. **Weld Endpoints**:  
   - Join axes into a wall network (`weld_endpoints`) before resolving door positions or building walls.  
   - **Applicability**: Mandatory for `door_positions` and `walls_with_openings`.  
   - **Counterexample**: R07 published before welding, resulting in rejected door positions.  

5. **Target-Specific Branching**:  
   - **Door Positions**:  
     - Resolve door positions (`resolve_door_positions`) after welding.  
     - **Applicability**: Directly required for `door_positions` target (R01, R07).  
   - **Floor Slabs**:  
     - Trace rooms (`trace_rooms`) and build floor slabs (`build_floor_slabs`) after welding.  
     - **Applicability**: Required for `floor_slabs` (R02, R12).  
   - **Walls with Openings**:  
     - Build wall footprints (`build_wall_footprints`), extrude walls (`extrude_walls`), resolve door positions, then cut openings (`cut_openings`).  
     - **Applicability**: For `walls_with_openings` (R05, R14).  

**Unresolved Cases**:  
- **Missing Sheets**: If only one sheet is available (e.g., R11), calibrate both sheets sequentially.  
- **Order of Wall Processing**: For `walls_with_openings`, must extrude walls before cutting openings (R05).  
- **Redundant Steps**: Some trajectories (e.g., R03) included unnecessary steps (e.g., `trace_rooms`), but others (e.g., R05) skipped them.  

**Skill Summary**:  
The pipeline prioritizes calibrating, stitching, and aligning wall axes before branching into target-specific workflows. All steps must be completed in sequence to ensure valid outputs, with exceptions only when starting stock includes preprocessed intermediates (e.g., `room_boundaries`).