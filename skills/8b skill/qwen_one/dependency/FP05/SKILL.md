

### Reusable Skill: **Floor-Plan Construction Workflow**

#### **Supported Rules**
1. **Calibration & Stitching**  
   - **Rule**: Begin with calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitch them into an assembled plan.  
   - **Applicability**: Required for all tasks involving spatial alignment (e.g., `door_positions`, `walls_with_openings`).  
   - **Counterexample**: Trajectory R05 failed by skipping calibration, leading to incomplete axes.  

2. **Axis Extraction & Splitting**  
   - **Rule**: Extract wall axes (`extract_wall_axes`) and split them at intersections (`split_intersections`).  
   - **Applicability**: Necessary for wall network creation and door positioning.  
   - **Counterexample**: R04 omitted splitting axes, leading to failed door resolution.  

3. **Wall Network & Footprints**  
   - **Rule**: Weld endpoints into a wall network (`weld_endpoints`) and build wall footprints (`build_wall_footprints`).  
   - **Applicability**: Required for wall extrusion and room boundary tracing.  
   - **Counterexample**: R03 skipped footprints, causing incomplete wall solids.  

4. **Door Positioning & Openings**  
   - **Rule**: Resolve door positions (`resolve_door_positions`) and cut openings (`cut_openings`) after wall extrusion.  
   - **Applicability**: Critical for `walls_with_openings` and `complete_model`.  
   - **Counterexample**: R03 failed to resolve door positions before cutting openings.  

5. **Floor Slabs & Final Assembly**  
   - **Rule**: Trace rooms (`trace_rooms`) and build floor slabs (`build_floor_slabs`) for room-specific deliverables.  
   - **Applicability**: Required for `floor_slabs` and `complete_model`.  
   - **Counterexample**: R07 omitted room tracing, leading to rejected floor slabs.  

#### **Unresolved Cases**
- **Order Dependency**: Some steps (e.g., `extrude_walls`) depend on prior wall footprints, but trajectories like R09 and R16 demonstrate that extrusion can be delayed if not required.  
- **Conditional Steps**: Publishing requires all target-specific outputs (e.g., `walls_with_openings` for wall models vs. `floor_slabs` for room floors).  

#### **Key Observations**
- **Common Sequence**: Calibration → Stitching → Axes → Splitting → Welding → Footprints → Extrusion/Tracing → Door Resolution → Openings/Floors.  
- **Failure Patterns**: Missing steps (e.g., `split_intersections`, `trace_rooms`) or incorrect order (e.g., publishing before door resolution) lead to rejections.  
- **Reusability**: The core workflow is consistent across tasks, with variations in final steps based on the required output.  

#### **Skill Summary**
This skill ensures the correct sequence of spatial alignment, structural preparation, and detail refinement to meet deliverables. It prioritizes prerequisite steps (calibration, axis processing, wall networks) and adapts to task-specific requirements (door openings, floor slabs). Unresolved dependencies are preserved for cases where steps are optional or context-dependent.