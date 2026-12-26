# Floor-Plan Model Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a complete floor-plan model (`complete_model`) containing structural walls with scheduled door openings and room-specific floor slabs, using fragmented inputs and calibration steps.  

## Possible Strategies  
1. **Verify starting_stock**: Confirm `east_metric` and `source_sheets` are available.  
2. **Calibrate and stitch**: Calibrate west fragment (`calibrate_west_sheet`), then stitch sheets (`stitch_sheets`) to form `assembled_plan`.  
3. **Wall network construction**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to generate `wall_network`.  
4. **Door positioning**: Resolve door positions (`resolve_door_positions`) using `assembled_plan`.  
5. **Wall processing**: Extrude walls (`extrude_walls`) to create `wall_solids`, then cut openings (`cut_openings`) to produce `walls_with_openings`.  
6. **Room and floor generation**: Trace room boundaries (`trace_rooms`), then build floor slabs (`build_floor_slabs`).  
7. **Final verification**: Confirm `walls_with_openings` and `floor_slabs` are in inventory before publishing.  

## Retrieved Lessons  
- **floor-plan-assembly-publication-workflow**: Requires `assembled_plan`, `wall_network`, and `room_boundaries` for structural coherence.  
- **dependency-fp01-r11**: Highlights that `walls_with_openings` must be explicitly generated via `cut_openings` after `resolve_door_positions`.  
- **dependency-fp01-r10**: Emphasizes that `publish` succeeds only when all required artifacts (`floor_slabs`, `walls_with_openings`) are confirmed.  
- **dependency-fp01-r08**: Confirms that `walls_with_openings` is a mandatory deliverable component, not inferable from floor slabs alone.  

## Execution Checklist  
1. **Inspect starting_stock**: Verify `east_metric` and `source_sheets` are available. If `west_metric` is missing, calibrate it (`calibrate_west_sheet`).  
2. **Stitch fragments**: Use `stitch_sheets` to combine `east_metric` and `source_sheets` into `assembled_plan`.  
3. **Extract wall axes**: Run `extract_wall_axes` to generate `wall_axes`.  
4. **Process axes**: Split intersections (`split_intersections`) and weld endpoints (`weld_endpoints`) to form `wall_network`.  
5. **Resolve door positions**: Execute `resolve_door_positions` to locate openings in model coordinates.  
6. **Generate wall solids**: Use `extrude_walls` to create `wall_solids`.  
7. **Cut openings**: Apply `cut_openings` to produce `walls_with_openings`.  
8. **Trace rooms**: Run `trace_rooms` to derive `room_boundaries`.  
9. **Build floor slabs**: Execute `build_floor_slabs` to generate `floor_slabs`.  
10. **Publish**: Confirm `walls_with_openings` and `floor_slabs` are in inventory, then use `publish` to submit `complete_model`.  

## Cautions  
- **Avoid redundant processing**: Repeating steps like `stitch_sheets` or `extrude_walls` voids the candidate.  
- **Order dependencies**: `resolve_door_positions` must precede `cut_openings`; `walls_with_openings` must be confirmed before `publish`.  
- **Resource constraints**: Monitor work units (12 allocated) and calls (14 remaining) to prevent exhaustion mid-sequence.  
- **Inventory checks**: Ensure `assembled_plan` and `wall_network` are present before proceeding to door positioning.  

Current observations and environment feedback always override this skill.