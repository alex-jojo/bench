# Complete Floor-Wall Model with Doors

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with room floors and walls, ensuring all scheduled door openings are integrated.

## Possible Strategies
1. **Calibrate fragments** to align east/west sheets with the assembled plan.  
2. **Extract wall axes** and **split intersections** to define wall networks.  
3. **Weld endpoints** to form coherent wall structures.  
4. **Build wall footprints** and **extrude walls** to create full-height solids.  
5. **Resolve door positions** and **cut openings** to incorporate scheduled door openings.  
6. **Trace rooms** to define boundaries and validate room boundaries.  
7. **Build floor slabs** to finalize the plan.  
8. **Publish** the complete model only after all required outputs are confirmed.  

## Retrieved Lessons
- **sequential-floor-wall-construction**: Workflow structure for calibrating, aligning, and assembling components.  
- **dependency-fp02-r20**: Resource management ensures critical steps (e.g., `cut_openings`) are prioritized.  
- **dependency-fp02-r04**: Critical output `walls_with_openings` is required for deliverable validation.  

## Execution Checklist
- **Calibrate mosaic** (`calibrate_mosaic`) to align east/west fragments with `assembled_plan`.  
- **Extract wall axes** (`extract_wall_axes`) and **split intersections** (`split_intersections`) to define wall network axes.  
- **Weld endpoints** (`weld_endpoints`) to join wall segments into a unified network.  
- **Build wall footprints** (`build_wall_footprints`) and **extrude walls** (`extrude_walls`) to generate full-height wall solids.  
- **Resolve door positions** (`resolve_door_positions`) and **cut openings** (`cut_openings`) to create walls_with_openings.  
- **Trace rooms** (`trace_rooms`) to validate room boundaries and ensure alignment.  
- **Build floor slabs** (`build_floor_slabs`) to complete the floor plan.  
- **Publish** (`publish`) only when `floor_slabs`, `walls_with_openings`, `door_positions`, and `assembled_plan` are confirmed in inventory.  

## Cautions
- **Avoid redundant calibrations**: Use `assembled_plan` and `metric_mosaic` from starting stock to skip east/west sheet calibration if applicable.  
- **Door openings must be resolved before wall assembly**: Missing `walls_with_openings` will invalidate the deliverable.  
- **Verify all outputs**: Ensure `room_boundaries`, `wall_network`, and `split_axes` are present to validate final assembly.  
- **Resource constraints**: Work units and call limits require prioritizing critical steps (e.g., `cut_openings`) to meet submission criteria.  

Current observations and environment feedback always override this skill.