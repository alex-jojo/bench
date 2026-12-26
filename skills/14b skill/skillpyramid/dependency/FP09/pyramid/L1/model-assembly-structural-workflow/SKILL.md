---
name: model-assembly-structural-workflow
description: |
  High-level workflow for assembling floor-plan models with structural dependencies
---

# Model Assembly Workflow with Structural Dependencies

## Purpose
Define the hierarchical sequence of operations required to assemble a complete floor-plan model, including structural components, room boundaries, and door openings.

## When to Use
When constructing deliverables requiring `floor_slabs`, `walls_with_openings`, or `complete_model` from fragmented or calibrated input data.

## Inputs / Expected Context
- Starting_stock with `east_metric`, `west_metric`, or `assembled_plan`
- Calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`)
- Wall-axis processing tools (`extract_wall_axes`, `split_intersections`, `weld_endpoints`)
- Room boundary tools (`trace_rooms`)
- Structural generation tools (`build_floor_slabs`, `extrude_walls`, `cut_openings`)

## Workflow
1. **Fragment Calibration and Assembly**  
   - Calibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitch them (`stitch_sheets`) to produce `assembled_plan`.

2. **Wall Network Construction**  
   - Extract wall axes (`extract_wall_axes`) and split intersections (`split_intersections`).  
   - Weld endpoints (`weld_endpoints`) to form a connected `wall_network`.

3. **Room Boundary Identification**  
   - Use `trace_rooms` to generate `room_boundaries` from the wall network.

4. **Structural Component Generation**  
   - Build floor slabs (`build_floor_slabs`) using `room_boundaries`.  
   - Generate wall solids (`extrude_walls`) and cut openings (`cut_openings`) using `resolve_door_positions` to align door positions with model coordinates.

5. **Publication**  
   - Confirm all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are in inventory before calling `publish`.

## Verification
- Ensure `assembled_plan` is generated before axis extraction.  
- Validate `wall_network` is confirmed before `trace_rooms` or door positioning.  
- Confirm `floor_slabs` and `walls_with_openings` are present in inventory before publication.

## Constraints / Guardrails
- Operations must follow sequential dependencies (e.g., `weld_endpoints` must precede `trace_rooms`).  
- Repeating completed operations or submitting without required artifacts voids the workflow.  
- `publish` is valid only when all deliverable components are confirmed.

## Output
A complete floor-plan model with structural components (`floor_slabs`, `walls_with_openings`), room boundaries, and door openings, ready for publication.
