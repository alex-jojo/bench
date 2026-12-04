# Resolve Scheduled Door Positions  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Deliver scheduled door positions in model coordinates (`door_positions`) by calibrating drawing fragments, processing wall geometry, and resolving openings.  

## Possible Strategies  
1. **Assemble and calibrate** the drawing fragments (`stitch_sheets` → `calibrate_mosaic`) to establish a metric-aligned plan.  
2. **Extract and process wall geometry** (`extract_wall_axes` → `split_intersections` → `weld_endpoints`) to form a connected wall network.  
3. **Generate wall solids** (`extrude_walls`) to provide geometry for door positioning.  
4. **Resolve door positions** (`resolve_door_positions`) using model coordinates.  
5. **Publish** the deliverable once `door_positions` is confirmed in inventory.  

## Retrieved Lessons  
- **assemble-complete-floor-plan-model**: Confirms the sequence of wall geometry processing (axes, splits, welding) must precede door resolution.  
- **dependency-fp08-r14**: Emphasizes that `resolve_door_positions` must occur before `cut_openings` (though not required here, as the target is only `door_positions`).  
- **dependency-fp08-r04**: Links `resolve_door_positions` to `extrude_walls` (wall_solids must be present).  

## Execution Checklist  
1. **Inspect** starting_stock to confirm `source_sheets` are available.  
2. **Stitch sheets** (`stitch_sheets`) to produce `assembled_plan`.  
3. **Calibrate mosaic** (`calibrate_mosaic`) to align the plan and generate `metric_mosaic`.  
4. **Extract wall axes** (`extract_wall_axes`) → **Split intersections** (`split_intersections`) → **Weld endpoints** (`weld_endpoints`) to form `wall_network`.  
5. **Build wall footprints** (`build_wall_footprints`) to define wall boundaries.  
6. **Extrude walls** (`extrude_walls`) to generate `wall_solids` (required for door positioning).  
7. **Resolve door positions** (`resolve_door_positions`) to produce `door_positions`.  
8. **Publish** (`publish`) when `door_positions` is confirmed in inventory.  

## Cautions  
- Ensure `wall_solids` are generated before calling `resolve_door_positions`.  
- Avoid repeating operations (e.g., re-running `stitch_sheets` if `assembled_plan` is already present).  
- Verify that `metric_mosaic` is calibrated before processing wall geometry.  
- If `assembled_plan` or `metric_mosaic` are missing, the workflow may fail irreversibly.  

Current observations and environment feedback always override this skill.