---
name: dependency-fp04-r09
description: |
  Provisional Skill: **Generate Wall Solids and Cut Openings for Complete Model**
---

### Provisional Skill: **Generate Wall Solids and Cut Openings for Complete Model**

**Supported Rules:**  
- To deliver the `complete_model` (room floors and walls with door openings), **`walls_with_openings`** must be present in the inventory.  
- The trajectory shows that **`resolve_door_positions`** (producing `door_positions`) was completed, but **`cut_openings`** (requiring `wall_solids` as input) was never executed.  
- The failed `publish` attempt confirms that **`walls_with_openings`** was missing, despite `door_positions` being available.  

**Applicability:**  
- **Required Sequence:**  
  1. **`extrude_walls`** (to generate `wall_solids` from `wall_network`).  
  2. **`cut_openings`** (to produce `walls_with_openings` using `wall_solids` and `door_positions`).  
- These steps are **untested** in this trajectory but are **logically required** to fulfill the deliverable.  

**Unresolved Cases:**  
- The trajectory does not confirm whether `extrude_walls` or `cut_openings` would succeed if executed.  
- Alternative explanations (e.g., pre-existing `wall_solids` from unused steps) are **not ruled out** but **unsupported** by the observed inventory.  

**Observations from Trajectory R09:**  
- **Established:** `door_positions` alone is insufficient for submission.  
- **Ruled Out:** `publish` succeeds without `walls_with_openings`.  
- **Untested:** Whether `extrude_walls` → `cut_openings` would generate the required `walls_with_openings`.  

**Actionable Insight:** Future tasks must prioritize **`extrude_walls`** and **`cut_openings`** after `resolve_door_positions` to meet the deliverable requirements.
