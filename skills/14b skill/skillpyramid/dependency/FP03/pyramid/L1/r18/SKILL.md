---
name: dependency-fp03-r18
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

### Provisional Skill: Floor-Plan Model Assembly

**Established Rules from Observations (Trajectory R18):**  
1. **Required Sequence for `complete_model`:**  
   - `build_floor_slabs` (creates `floor_slabs`) must precede `publish`.  
   - `build_wall_footprints` → `extrude_walls` (produces `wall_solids`) → `resolve_door_positions` → `cut_openings` (produces `walls_with_openings`) are required for wall construction with openings.  
   - All artifacts (`floor_slabs`, `walls_with_openings`) must be in `available_outputs` before `publish` is valid.  

2. **Starting Stock Utilization:**  
   - Pre-existing outputs like `assembled_plan`, `wall_network` are reused without reprocessing.  
   - `room_boundaries` is generated via [reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries].  
   - No need to repeat operations already in `starting_stock` (e.g., `split_axes`, `east_metric`).  

3. **Dependency Order:**  
   - `extrude_walls` depends on `build_wall_footprints`.  
   - `cut_openings` depends on `resolve_door_positions` and `wall_solids`.  
   - `trace-rooms-for-room-boundaries` must execute before `build_floor_slabs`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `calibrate_mosaic` or `stitch_sheets` are required if `assembled_plan` were missing (not applicable here, as it was in `starting_stock`).  
- **Ruled Out:** Repeating operations like `build_wall_footprints` (already in `starting_stock`) would void the candidate.  

**Alternative Explanations:**  
- If `wall_solids` were missing, `extrude_walls` would be required.  
- `resolve_door_positions` might be reordered after `cut_openings` in some configurations, but this trajectory confirms the observed sequence.  

**Applicability:**  
This skill applies to tasks requiring `complete_model` with floors and walls with openings, given a `starting_stock` containing `assembled_plan` and `wall_network`.
