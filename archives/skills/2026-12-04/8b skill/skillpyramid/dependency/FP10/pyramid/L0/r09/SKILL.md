---
name: dependency-fp10-r09
description: |
  Provisional Skill: Wall Extrusion and Opening Preparation Are Critical for Complete Model
---

### Provisional Skill: Wall Extrusion and Opening Preparation Are Critical for Complete Model

**Supported Rules:**  
1. **Extrude Walls Before Openings:** To generate wall solids (`wall_solids`), the `extrude_walls` tool must be used prior to `cut_openings` to create `walls_with_openings`.  
   - **Applicability:** Required for any deliverable needing full-height walls with scheduled openings.  
   - **Evidence:** Trajectory R09 failed publication because `wall_solids` and `walls_with_openings` were missing from the inventory. These outputs are prerequisites for the `complete_model` deliverable.  

2. **Order of Operations Matters:** Tools like `trace_rooms` (`room_boundaries`) and `build_floor_slabs` (`floor_slabs`) can proceed independently but are insufficient without wall solids and openings.  
   - **Applicability:** Valid in cases where floor slabs and room boundaries are finalized but walls remain unextruded.  
   - **Evidence:** R09 included `floor_slabs` and `room_boundaries` but lacked wall solids, leading to rejection.  

**Unresolved Cases:**  
- **Alternative Explanation:** Could `metric_mosaic` or `assembled_plan` implicitly account for wall solids?  
  - **Rule Out:** The `metric_mosaic` (calibration of fragments) and `assembled_plan` (stitched sheets) do not replace the need for explicit wall solids (`wall_solids`) or openings (`walls_with_openings`).  
- **Untested Possibility:** Could `resolve_door_positions` (door_positions) suffice for openings without `cut_openings`?  
  - **Evidence Rules Out:** `door_positions` alone does not modify wall solids; `cut_openings` is required to create `walls_with_openings`.  

**Observations from R09:**  
- The trajectory successfully generated non-wall-related outputs (e.g., `room_boundaries`, `floor_slabs`) but omitted `extrude_walls` and `cut_openings`.  
- The publication rejection confirms that `wall_solids` and `walls_with_openings` are mandatory for the `complete_model` deliverable.  

**Conclusion:**  
This instance establishes that wall extrusion and opening preparation are indispensable steps. Future tasks must include `extrude_walls` followed by `cut_openings` to avoid publication failures.
