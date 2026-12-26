---
name: dependency-fp11-r04
description: |
  Provisional Skill: Wall Openings Require Extrusion and Cutting
---

### Provisional Skill: Wall Openings Require Extrusion and Cutting  
**Supported Rules**:  
1. **Extrude walls** to generate `wall_solids` before cutting openings.  
   - **Applicability**: Missing in trajectory R04; `wall_solids` is not produced, preventing `cut_openings` (required for `walls_with_openings`).  
   - **Observation**: Trajectory R04 skips `extrude_walls` and `cut_openings`, leading to publication rejection.  

2. **Door positions** (`door_positions`) are resolved independently of wall openings.  
   - **Applicability**: `resolve_door_positions` is executed but does not depend on `walls_with_openings`.  
   - **Observation**: `door_positions` is available in the inventory before publication, indicating no direct link to the missing output.  

**Unresolved Cases**:  
- **Alternative pathway**: Could `walls_with_openings` be generated without `wall_solids`?  
  - **Ruled out**: No tool in the inventory produces `walls_with_openings` directly. `cut_openings` explicitly requires `wall_solids` as input.  
- **Untested possibility**: Could `assembled_plan` or `source_sheets` implicitly encode openings?  
  - **Evidence**: Trajectory R04’s `assembled_plan` is present but not used to derive openings, and `source_sheets` are not processed further.  

**Conclusion**: The failure in R04 confirms that `extrude_walls` → `cut_openings` is mandatory. Other steps (e.g., `trace_rooms`, `resolve_door_positions`) are orthogonal. Future tasks must ensure `wall_solids` is generated before attempting openings.
