---
name: floor-plan-model-assembly-workflow
description: |
  Assemble a complete floor-plan model with rooms, walls, and openings
---

# Floor-Plan Model Assembly Workflow  

## Purpose  
Provide a high-level framework for assembling a complete floor-plan model, including room boundaries, wall solids with openings, and final publication.  

## When to Use  
When delivering a `complete_model` requiring both `floor_slabs` and `walls_with_openings`, or when assembling a unified plan from fragmented inputs.  

## Inputs / Expected Context  
- Starting_stock with at least one of:  
  - `assembled_plan` (stitched fragments)  
  - `wall_axes` or `wall_network`  
  - `east_metric`/`west_metric` (for calibration)  
- Required deliverables: `floor_slabs`, `walls_with_openings`, and `complete_model`  

## Workflow  
1. **Plan Calibration & Stitching**  
   - Calibrate missing fragments (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`)  
   - Stitch sheets (`stitch_sheets`) to assemble a unified plan (`assembled_plan`)  

2. **Wall-Axis Processing**  
   - Extract wall axes (`extract_wall_axes`)  
   [reuse skill: dependency-fp11-r20 | when: wall_axes extracted | provides: floor_slabs]  

3. **Wall Construction with Openings**  
   - Build wall footprints (`build_wall_footprints`)  
   - Extrude walls to full height (`extrude_walls`)  
   [reuse skill: dependency-fp11-r03 | when: door positions required | provides: door_positions]  
   - Cut openings in wall solids (`cut_openings`)  

4. **Final Publication**  
   - Confirm all required outputs (`floor_slabs`, `walls_with_openings`) are in inventory  
   - Submit via `publish`  

## Verification  
- All required outputs (`floor_slabs`, `walls_with_openings`, `complete_model`) must be confirmed in inventory before publication.  
- The reuse of `dependency-fp11-r20` ensures `split_intersections`, `weld_endpoints`, `trace_rooms`, and `build_floor_slabs` are completed successfully to enable downstream operations.  
- Intermediate steps (e.g., `extrude_walls`, `cut_openings`) must complete successfully to enable downstream operations.  

## Constraints / Guardrails  
- Operations must follow sequential dependencies (e.g., `trace_rooms` must precede `build_floor_slabs`).  
- Repeating operations or skipping required steps (e.g., omitting `split_intersections`) voids the candidate.  
- Publication fails if any required output (e.g., `floor_slabs`) is missing from inventory.  

## Output  
A complete floor-plan model with:  
- Enclosed room floor slabs (`floor_slabs`)  
- Full-height walls with openings (`walls_with_openings`)  
- Verified `complete_model` deliverable
