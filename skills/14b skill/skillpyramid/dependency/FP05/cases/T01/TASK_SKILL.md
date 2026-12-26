# Floor-Plan Model Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Construct a `complete_model` containing `floor_slabs` and `walls_with_openings` by assembling source sheets, building structural elements, and calibrating components.  

## Possible Strategies  
1. Assemble source sheets into a unified plan using `stitch_sheets`.  
2. Construct wall footprints (`build_wall_footprints`) and floor slabs (`build_floor_slabs`).  
3. Generate a connected wall network via `extract_wall_axes` → `split_intersections` → `weld_endpoints`.  
4. Extrude walls into solids (`extrude_walls`), resolve door positions (`resolve_door_positions`), and cut openings (`cut_openings`).  
5. Verify all required outputs are present before publishing.  

## Retrieved Lessons  
- **dependency-fp05-r04**: Walls with openings require `extrude_walls` and `cut_openings` after wall network construction.  
- **dependency-fp05-r20**: Wall model construction depends on a validated wall network derived from axes and endpoints.  
- **dependency-fp05-r11**: Door positioning requires a finalized wall network derived from `extract_wall_axes` and `split_intersections`.  

## Execution Checklist  
1. **Assemble source sheets**: Use `stitch_sheets` to combine east/west fragments into `assembled_plan`.  
2. **Extract wall axes**: Run `extract_wall_axes` on `assembled_plan` → produces `wall_axes`.  
3. **Split and weld axes**: Execute `split_intersections` → `weld_endpoints` to create `wall_network`.  
4. **Build floor slabs**: Use `build_floor_slabs` to generate `floor_slabs`.  
5. **Extrude walls**: Apply `extrude_walls` using `wall_network` → produces `wall_solids`.  
6. **Resolve door positions**: Run `resolve_door_positions` → produces `door_positions`.  
7. **Cut openings**: Use `cut_openings` with `wall_solids` and `door_positions` → produces `walls_with_openings`.  
8. **Verify inventory**: Confirm `floor_slabs`, `walls_with_openings`, and `room_boundaries` (via `trace_rooms` if needed) are present.  
9. **Publish model**: Use `publish` to export `complete_model`.  

## Cautions  
- Avoid reusing incomplete or unvalidated `wall_axes` or `door_positions`.  
- Ensure `wall_network` is fully constructed before extruding walls or cutting openings.  
- Do not repeat processing steps (e.g., `split_intersections` after `weld_endpoints`).  
- Monitor work_units to prevent exhaustion during extrusion and cutting operations.  
- Confirm all required outputs are in `available_outputs` before invoking `publish`.  

Current observations and environment feedback always override this skill.