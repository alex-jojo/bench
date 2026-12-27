# Floor-Plan Modeling Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A standardized workflow for creating floor plans through sequential tool use, calibration, and final assembly, ensuring all scheduled door openings are integrated.

## Possible Strategies
1. **Calibrate Fragments**: Align east/west sheets using `calibrate_east_sheet`/`calibrate_west_sheet` (if not in starting stock).  
2. **Stitch Plan**: Combine fragments into an assembled plan via `stitch_sheets`.  
3. **Calibrate Mosaic**: Align the assembled plan with `calibrate_mosaic` (if required).  
4. **Extract Axes**: Identify wall axes with `extract_wall_axes`.  
5. **Split Intersections**: Process axes at junctions with `split_intersections`.  
6. **Weld Endpoints**: Unify wall endpoints into a network via `weld_endpoints`.  
7. **Trace Rooms**: Define room boundaries with `trace_rooms`.  
8. **Build Structures**: Generate floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`).  
9. **Extrude Walls**: Create full-height walls via `extrude_walls`.  
10. **Resolve Doors**: Locate openings with `resolve_door_positions`.  
11. **Cut Openings**: Modify walls with `cut_openings` to include door placements.  
12. **Publish Model**: Finalize with `publish` after all artifacts are confirmed.  

## Retrieved Lessons
- **floor-plan-modeling-sequence**: Ensures calibration, assembly, and structural steps are sequential.  
- **sequential-floor-plan-modeling-workflow**: Validates dependency chains (e.g., `trace_rooms` → `build_floor_slabs`).  
- **dependency-fp09-r03**: Highlights the need for calibration (`calibrate_mosaic`) when starting stock lacks fully aligned fragments.  

## Execution Checklist
1. **Check Starting Stock**: Confirm `east_metric` and `source_sheets` are available.  
2. **Calibrate West Sheet**: Run `calibrate_west_sheet` if `west_metric` is missing.  
3. **Stitch Sheets**: Use `stitch_sheets` to combine `east_metric` and `west_metric`.  
4. **Calibrate Mosaic**: Execute `calibrate_mosaic` to align the assembled plan (if required).  
5. **Extract Wall Axes**: Run `extract_wall_axes` to identify wall axes.  
6. **Split Intersections**: Process `split_intersections` to handle junctions.  
7. **Weld Endpoints**: Use `weld_endpoints` to unify wall networks.  
8. **Trace Rooms**: Run `trace_rooms` to define room boundaries.  
9. **Build Floors/Walls**: Execute `build_floor_slabs` and `build_wall_footprints`.  
10. **Extrude Walls**: Generate full-height walls via `extrude_walls`.  
11. **Resolve Doors**: Use `resolve_door_positions` to locate openings.  
12. **Cut Openings**: Modify walls with `cut_openings` to include doors.  
13. **Publish**: Call `publish` only when `floor_slabs`, `wall_solids`, `walls_with_openings`, and `assembled_plan` are confirmed.  

## Cautions
- **Avoid Repeats**: Do not re-run completed operations (e.g., `calibrate_east_sheet` if already in starting stock).  
- **Calibration Order**: Ensure `calibrate_mosaic` is executed before `stitch_sheets` if fragments are misaligned.  
- **Door Dependency**: `resolve_door_positions` requires validated wall networks (`weld_endpoints`).  
- **Resource Limits**: Use `inspect` to verify available outputs before proceeding to conserve work units.  
- **Final Check**: Confirm `complete_model` is explicitly required and all artifacts are in `available_outputs` before publishing.  

Current observations and environment feedback always override this skill.