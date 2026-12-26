---
name: dependency-fp01-r08
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Extrude walls to generate `wall_solids` before cutting openings.**  

**Observations establish:**  
- The trajectory included `weld_endpoints` (producing `wall_network`) but **omitted `extrude_walls`** (required to produce `wall_solids`).  
- `cut_openings` (needed for `walls_with_openings`) was not executed, as `wall_solids` were unavailable.  
- The final `publish` failed because `walls_with_openings` (a required output) was missing.  

**Untested possibility vs. ruled-out case:**  
- **Untested:** Could `wall_network` (from `weld_endpoints`) suffice for door positioning without `wall_solids`?  
- **Ruled out:** The tools explicitly require `wall_solids` as input for `cut_openings`, and the trajectory’s failure confirms that `wall_solids` are **essential** for producing `walls_with_openings`.  

**Alternative explanations preserved:**  
- The `publish` rejection might also depend on unmet dependencies like `room_boundaries` or `assembled_plan`, but the trajectory’s steps included these. The critical gap remains `wall_solids` → `cut_openings`.  

**Applicability:**  
This rule applies to workflows requiring wall openings, ensuring `extrude_walls` is executed before `cut_openings` to avoid missing outputs.
