

### Skill: **Floor-Plan Assembly Workflow**  
**Supported Rules**:  
1. **Sheet Calibration & Stitching**:  
   - Calibrate east/west sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitch them into an assembled plan (`stitch_sheets`) to align fragments.  
   - **Applicability**: Required for all tasks involving fragmented drawings (e.g., `door_positions`, `walls_with_openings`).  

2. **Wall Network Construction**:  
   - Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to create a coherent wall network.  
   - **Applicability**: Mandatory for wall-related tasks (e.g., `walls_with_openings`, `floor_slabs`).  

3. **Wall & Floor Construction**:  
   - Build wall footprints (`build_wall_footprints`), extrude walls into solids (`extrude_walls`), and trace rooms (`trace_rooms`) to generate floor slabs (`build_floor_slabs`).  
   - **Applicability**: Required for room-specific deliverables (e.g., `floor_slabs`).  

4. **Door Positioning**:  
   - Resolve door positions (`resolve_door_positions`) and cut openings (`cut_openings`) into wall solids.  
   - **Applicability**: Critical for tasks requiring door openings (e.g., `walls_with_openings`).  

**Unresolved Cases**:  
- **Order Dependency**: Some workflows (e.g., `R03`) failed due to premature publishing without completing all steps (e.g., missing `trace_rooms` for `floor_slabs`).  
- **Tool Variability**: Tasks like `door_positions` require `resolve_door_positions` directly, while `walls_with_openings` need additional steps like `cut_openings`.  

**Citations**:  
- **Success**: R01 (door positions), R02 (floor slabs), R06 (walls_with_openings), R09 (complete_model).  
- **Failure**: R03, R04, R07, R10 (missing steps or incorrect order).  

**Note**: Always validate intermediate outputs (e.g., `assembled_plan`, `wall_network`) before proceeding to ensure no missing dependencies.