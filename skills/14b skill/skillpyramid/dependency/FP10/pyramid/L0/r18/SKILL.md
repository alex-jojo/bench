---
name: dependency-fp10-r18
description: |
  Provisional Skill: **Wall Opening Workflow**
---

### Provisional Skill: **Wall Opening Workflow**

**Supported Rule:**  
To deliver `walls_with_openings`, the sequence **build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings** is effective. Observations from trajectory **R18** confirm that this chain produces the required output when starting from `assembled_plan` and `wall_network` in the inventory. 

**Applicability:**  
This rule applies when the starting stock includes `assembled_plan`, `wall_network`, and other foundational elements (e.g., `split_axes`, `room_boundaries`). The steps reuse existing outputs (e.g., `wall_axes` from starting_stock) and avoid redundant processing.

**Unresolved Cases:**  
- **Untested Possibility:** Could `resolve_door_positions` be omitted if openings are pre-defined in `assembled_plan`?  
- **Evidence-Ruled-Out Case:** Attempting `cut_openings` without prior `resolve_door_positions` would fail, as `door_positions` is a required input for `cut_openings` (per trajectory R18's step 4).  

**Alternative Explanations:**  
Other sequences (e.g., reordering `extrude_walls` and `resolve_door_positions`) might work if `door_positions` can be derived independently. However, R18’s success depends on resolving positions before cutting.  

**Cited Trajectory:** R18 (steps 1–4).
