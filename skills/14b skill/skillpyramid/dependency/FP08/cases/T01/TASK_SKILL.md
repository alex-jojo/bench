# Assemble Complete Floor-Plan Model  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate a `complete_model` deliverable by processing source sheets into floor slabs, walls with door openings, and validating all required outputs.  

## Possible Strategies  
1. **Stitch source sheets** into an assembled plan (`assembled_plan`).  
2. **Calibrate** the assembled plan to produce `metric_mosaic`.  
3. **Extract wall axes**, split intersections, and weld endpoints to form a connected wall network.  
4. **Generate wall footprints** and trace room boundaries.  
5. **Build floor slabs** for enclosed rooms.  
6. **Extrude walls** to generate `wall_solids`, then resolve door positions and cut openings to produce `walls_with_openings`.  
7. **Publish** the model only when `floor_slabs` and `walls_with_openings` are confirmed.  

## Retrieved Lessons  
- **assemble-complete-floor-plan-model**: Wall geometry processing (axis extraction, splitting, welding) must precede floor slab generation and opening operations.  
- **dependency-fp08-r04**: `extrude_walls` must generate `wall_solids` before `cut_openings` can be applied.  
- **dependency-fp08-r14**: `resolve_door_positions` must occur before `cut_openings` to ensure accurate door placement.  
- **dependency-fp08-r19**: Scheduled openings require `resolve_door_positions` to map door locations in model coordinates.  

## Execution Checklist  
1. **Stitch source sheets** using `stitch_sheets` to produce `assembled_plan`.  
2. **Calibrate** the assembled plan with `calibrate_mosaic` to generate `metric_mosaic`.  
3. **Extract wall axes** (`extract_wall_axes`) → **Split intersections** (`split_intersections`) → **Weld endpoints** (`weld_endpoints`) to form `wall_network`.  
4. **Build wall footprints** (`build_wall_footprints`) to define wall boundaries.  
5. **Trace rooms** (`trace_rooms`) to identify `room_boundaries`.  
6. **Generate floor slabs** (`build_floor_slabs`) for enclosed rooms.  
7. **Extrude walls** (`extrude_walls`) using `wall_footprints` to produce `wall_solids`.  
8. **Resolve door positions** (`resolve_door_positions`) to generate `door_positions`.  
9. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` to produce `walls_with_openings`.  
10. **Verify** inventory contains `floor_slabs` and `walls_with_openings`.  
11. **Publish** (`publish`) the `complete_model` deliverable.  

## Cautions  
- **Order dependency**: Repeating operations (e.g., re-running `extrude_walls`) or skipping critical steps (e.g., `resolve_door_positions` before `cut_openings`) permanently voids the candidate.  
- **Work unit budget**: Ensure all steps fit within the 12 available work units.  
- **Inventory checks**: Confirm `floor_slabs` and `walls_with_openings` are present before submitting.  
- **Starting stock assumptions**: If `assembled_plan` or `metric_mosaic` are already present, skip stitching or calibration steps.  

Current observations and environment feedback always override this skill.