---
name: assemble-complete-floor-plan-model
description: |
  Assemble a complete floor-plan model by sequentially processing wall geometry, generating floor slabs, and cutting scheduled openings.
---

# Assemble Complete Floor-Plan Model  

## Purpose  
Provide a high-level procedural framework for assembling a complete floor-plan model (`complete_model`) by composing wall geometry processing, floor slab generation, and door opening integration.  

## When to Use  
When the goal is to deliver a complete floor-plan model with rooms, walls, and scheduled door openings, requiring `floor_slabs` and `walls_with_openings` as deliverables.  

## Inputs / Expected Context  
- `assembled_plan` (from prior sheet stitching)  
- `wall_footprints` (from wall footprint construction)  
- `metric_mosaic` (from calibration of the assembled plan)  
- `source_sheets` (for initial geometry)  

## Workflow  
1. **Process Wall Geometry**:  
   - Extract wall axes (`extract_wall_axes`) → Split intersections (`split_intersections`) → Weld endpoints into a connected wall network (`weld_endpoints`).  
2. **Generate Wall Footprints**:  
   - Use `build_wall_footprints` to define wall boundaries.  
3. **Trace Rooms**:  
   - Identify room boundaries (`trace_rooms`) to contextualize openings.  
4. **Generate Floor Slabs**:  
   - Execute `build_floor_slabs` to produce `floor_slabs` for enclosed rooms.  
5. **Prepare Wall Openings**:  
   - Extrude walls (`extrude_walls`) to generate `wall_solids`.  
   - Resolve door positions (`resolve_door_positions`) using model coordinates.  
   - Cut openings in walls (`cut_openings`) to produce `walls_with_openings`.  
6. **Publish Model**:  
   - Confirm `floor_slabs` and `walls_with_openings` are in inventory → Use `publish` to export the `complete_model`.  

## Verification  
- Confirm `floor_slabs` and `walls_with_openings` are present in `available_outputs`.  
- Ensure no irreversible voiding occurred during sequential processing.  

## Constraints / Guardrails  
- **Order Dependency**: Wall geometry processing (axis extraction, splitting, welding) must precede floor slab generation and opening operations.  
- **Irreversible Actions**: Repeating completed operations or skipping critical steps (e.g., `resolve_door_positions` before `cut_openings`) permanently voids the candidate.  
- **Inventory Requirements**: `assembled_plan` and `metric_mosaic` must be present in starting stock for alignment and calibration.  

## Output  
A complete floor-plan model (`complete_model`) with `floor_slabs` for rooms and `walls_with_openings` incorporating scheduled door positions.
