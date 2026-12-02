---
name: dependency-fp04-r18
description: |
  Provisional Skill: Completing a Floor-Plan Model
---

### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Dependencies:**  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` are foundational steps for wall network and room boundaries.  
   - `cut_openings` and `resolve_door_positions` are prerequisites for `walls_with_openings`, which is critical for the `complete_model` deliverable.  
   - `build_floor_slabs` must be executed after `trace_rooms` to finalize floor structures.  

2. **Inventory Validation:**  
   - The `complete_model` requires `walls_with_openings` (missing in R18) and `floor_slabs` (unattempted in R18).  
   - `metric_mosaic` and `assembled_plan` (from starting_stock) are sufficient for calibration but insufficient alone.  

**Observations Established:**  
- In **trajectory R18**, the failure to execute `cut_openings`, `resolve_door_positions`, and `build_floor_slabs` directly caused the `publish` rejection.  
- The sequence up to `trace_rooms` (steps 1–5) produced valid intermediate outputs (`wall_network`, `room_boundaries`), but omitted critical steps for door openings and floors.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `walls_with_openings` be generated without `resolve_door_positions` (e.g., via alternative tools)?  
- **Ruled Out:** The absence of `walls_with_openings` and `floor_slabs` in the final inventory definitively invalidates the `complete_model` deliverable.  

**Alternative Explanations:**  
- The `metric_mosaic` (from starting_stock) might have been intended for calibration, but its presence does not substitute for door-opening or floor-slabs processing.  
- The `assembled_plan` (from starting_stock) may have been sufficient for wall footprints, but `build_wall_footprints` was explicitly executed, indicating a need for explicit wall construction.  

**Citation:** Trajectory R18 (steps 1–6) demonstrates that omitting door-opening and floor-slabs steps leads to rejection, while foundational steps (split_intersections, weld_endpoints, etc.) are valid but incomplete.
