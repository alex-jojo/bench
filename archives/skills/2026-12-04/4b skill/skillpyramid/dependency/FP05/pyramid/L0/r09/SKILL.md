---
name: dependency-fp05-r09
description: |
  **Skill:** Assembling a floor-plan model requires sequentially applying wall construction, door positioning, and floor slab generation using available outputs, followed by publication when all artifacts are confirmed.
---

**Skill:** Assembling a floor-plan model requires sequentially applying wall construction, door positioning, and floor slab generation using available outputs, followed by publication when all artifacts are confirmed.  

**Supported Rules:**  
- **Order of Operations:** `extrude_walls` (wall_solids) → `resolve_door_positions` (door_positions) → `cut_openings` (walls_with_openings) → `trace_rooms` (room_boundaries) → `build_floor_slabs` (floor_slabs) must be executed in sequence to ensure spatial coherence.  
- **Reuse of Inputs:** Starting outputs like `assembled_plan`, `split_axes`, and `wall_network` are leveraged to avoid redundant processing.  
- **Publication Condition:** `publish` is triggered only when all required artifacts (`floor_slabs`, `walls_with_openings`, `door_positions`, etc.) are confirmed in `available_outputs`.  

**Untested Possibility:** Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) might be unnecessary if `assembled_plan` is already valid, though this is not explicitly ruled out by the trajectory.  

**Evidence-Ruled-Out Cases:**  
- `stitch_sheets` and `build_wall_footprints` were not used, indicating they are not required for this specific deliverable.  
- Repeating prior steps (e.g., `extrude_walls` again) would void the candidate, as confirmed by the single-use processing rule.  

**Unresolved Case:** Whether `calibrate_mosaic` is needed to finalize the assembled plan remains untested, as `assembled_plan` is already in the starting stock.
