---
name: dependency-fp04-r19
description: |
  Provisional Skill: Wall Model Construction for Scheduled Openings
---

### Provisional Skill: Wall Model Construction for Scheduled Openings

**Supported Rule:**  
To deliver `walls_with_openings`, execute the sequence:  
1. **`build_wall_footprints`** (requires no inputs, produces `wall_footprints`)  
2. **`extrude_walls`** (requires `wall_footprints`, produces `wall_solids`)  
3. **`resolve_door_positions`** (requires `wall_solids`, produces `door_positions`)  
4. **`cut_openings`** (requires `wall_solids` and `door_positions`, produces `walls_with_openings`).  

**Applicability:**  
This sequence is valid when starting_stock includes `wall_footprints` (as in R19) or when `build_wall_footprints` is explicitly needed. The required output `walls_with_openings` depends on prior completion of `extrude_walls` and `resolve_door_positions`.  

**Observations from R19:**  
- `build_wall_footprints` was required to generate `wall_footprints` (missing in starting_stock).  
- `extrude_walls` built `wall_solids`, a prerequisite for `resolve_door_positions` and `cut_openings`.  
- `resolve_door_positions` provided `door_positions` to `cut_openings`, which finalized `walls_with_openings`.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `resolve_door_positions` be omitted if openings are pre-defined in `wall_footprints`?  
- **Evidence-Ruled Out:** `cut_openings` cannot proceed without both `wall_solids` and `door_positions` (R19’s success confirms this dependency).  

**Alternative Explanations:**  
If starting_stock already included `wall_solids` and `door_positions`, skipping earlier steps might be viable. However, R19’s trajectory confirms the full sequence is necessary when those artifacts are missing.
