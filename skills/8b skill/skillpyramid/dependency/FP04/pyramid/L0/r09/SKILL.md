---
name: dependency-fp04-r09
description: |
  Skill: Wall Solidification and Opening Integration
---

### Skill: Wall Solidification and Opening Integration  
**Supported Rules:**  
1. **Extrusion Requirement:** Wall solids (`wall_solids`) must be generated via `extrude_walls` before openings can be cut.  
2. **Opening Integration:** Scheduled door positions (`door_positions`) require `cut_openings` to produce `walls_with_openings`, a critical component of `complete_model`.  
3. **Order Dependency:** `extrude_walls` and `cut_openings` must precede `publish` to ensure all structural elements (floors, walls, openings) are finalized.  

**Applicability:**  
- **Valid in this instance:** The trajectory omitted `extrude_walls` and `cut_openings`, leaving `wall_network` and `door_positions` incomplete. The failed `publish` confirms these steps are mandatory.  
- **Unresolved Cases:** If `wall_solids` already exist (e.g., from prior processing), `cut_openings` might be skipped. However, this instance’s starting stock did not include `wall_solids`.  

**Untested Possibility:**  
- Could `walls_with_openings` be derived directly from `wall_network` and `door_positions` without `extrude_walls`? The evidence rules this out, as `wall_network` represents endpoints, not solid geometry.  

**Observations:**  
- Trajectory R09’s `publish` failure aligns with missing `walls_with_openings` (required for `complete_model`).  
- `door_positions` alone cannot create openings; they must be applied to solid walls.  

**Alternative Explanations:**  
- If `wall_solids` were pre-existing (not in starting stock), `cut_openings` might be redundant. However, this instance’s steps did not include `extrude_walls`, so `wall_solids` were never generated.
