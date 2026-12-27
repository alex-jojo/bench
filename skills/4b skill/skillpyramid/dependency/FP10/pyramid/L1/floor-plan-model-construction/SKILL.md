---
name: floor-plan-model-construction
description: |
  **High-level abstraction of sequential spatial modeling workflows for architectural floor plans.**
---

# Floor Plan Model Construction  

## Purpose  
A higher-level pattern for composing lower-level skills to build complete architectural floor plans through sequential calibration, spatial definition, and finalization.  

## When to Use  
- When constructing floor plans requiring calibrated fragments, wall networks, room boundaries, and final model validation.  
- For workflows involving spatial modeling with dependencies on calibration, axis extraction, wall construction, and opening processing.  

## Inputs / Expected Context  
- Starting stock with `assembled_plan` and `metric_mosaic`.  
- Intermediate outputs from calibration (`east_metric`, `west_metric`, `metric_mosaic`), axis extraction (`wall_axes`, `split_axes`), and wall construction (`wall_solids`, `wall_network`).  
- Required deliverables: `floor_slabs`, `walls_with_openings`, `door_positions`, and `complete_model`.  

## Workflow  
1. **Calibrate Fragments**: Use `calibrate_mosaic` or fragment-specific tools (`calibrate_east_sheet`, `calibrate_west_sheet`) to align fragments in a common frame.  
2. **Extract Axes**: Generate wall axes (`extract_wall_axes`) and split intersections (`split_intersections`) to define spatial relationships.  
3. **Build Wall Network**: Weld endpoints (`weld_endpoints`) to connect wall segments, then trace rooms (`trace_rooms`) to identify boundaries.  
4. **Construct Walls**: Extrude walls (`extrude_walls`) and build footprints (`build_wall_footprints`) to create full-height wall solids.  
5. **Process Openings**: Resolve door positions (`resolve_door_positions`) and cut openings (`cut_openings`) to finalize wall details.  
6. **Finalize Model**: Build floor slabs (`build_floor_slabs`) and stitch sheets (`stitch_sheets`) to complete the model.  
7. **Publish**: Validate all outputs (`floor_slabs`, `walls_with_openings`, `complete_model`) before final submission.  

## Verification  
- Confirm all required deliverables (`floor_slabs`, `walls_with_openings`, `complete_model`) are in `available_outputs`.  
- Ensure no missing dependencies (e.g., `wall_solids`, `room_boundaries`, `door_positions`) exist in the inventory.  

## Constraints / Guardrails  
- Sequential processing is required; reordering steps may void candidates.  
- Calibration tools (`calibrate_mosaic`, `calibrate_east_sheet`) must be used before stitching or finalization.  
- No redundant processing allowed; single-use tools cannot be repeated.  

## Output  
A complete floor plan model (`complete_model`) validated through sequential calibration, spatial definition, and finalization steps.
