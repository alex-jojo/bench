---
name: dependency-fp09-r14
description: |
  Provisional Skill: Wall Model Assembly Sequence
---

### Provisional Skill: Wall Model Assembly Sequence

**Supported Rule:**  
To deliver `walls_with_openings`, process the following sequence after confirming `assembled_plan` and `door_positions` are available:  
1. **[reuse skill: process-structural-axes | when: structural base required | provides: processed axes and plan]**  
2. **`weld_endpoints`** (from `split_axes` → `wall_network`)  
3. **`resolve_door_positions`** (→ `door_positions`)  
4. **`trace_rooms`** (uses `assembled_plan` and `wall_network` → `room_boundaries`)  
5. **`build_wall_footprints`** (uses `wall_network` → `wall_footprints`)  
6. **`extrude_walls`** (from `wall_footprints` → `wall_solids`)  
7. **`cut_openings`** (uses `wall_solids` and `door_positions` → `walls_with_openings`)  

**Applicability:**  
- Confirmed by trajectory **R14**, which successfully executed this sequence with no voided candidates.  
- Starting_stock now includes `door_positions` (via `resolve_door_positions`) and relies on `process-structural-axes` for `assembled_plan` and `split_axes`.  

**Unresolved Cases:**  
- **Untested:** Whether `trace_rooms` could be skipped if `room_boundaries` are not explicitly required for `walls_with_openings`.  
- **Evidence Rules Out:** Repeating operations (e.g., re-running `split_intersections` after `weld_endpoints`) would void the candidate, as observed in the "processing is single-use" rule.  

**Alternative Explanations:**  
- `build_wall_footprints` might depend on `room_boundaries` (as inferred from trajectory R14’s step 5, which occurs after `trace_rooms`).  
- `extrude_walls` requires `wall_footprints` but does not explicitly depend on `room_boundaries`.  

**Citations:**  
- Trajectory **R14** steps 1–7 confirm the sequence’s validity.  
- `process-structural-axes` now handles calibration, stitching, axis extraction, and splitting as a shared prerequisite.
