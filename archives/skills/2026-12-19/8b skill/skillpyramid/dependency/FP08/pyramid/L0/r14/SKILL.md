---
name: dependency-fp08-r14
description: |
  Provisional Skill: **Prerequisite Ordering for Wall Openings**
---

### Provisional Skill: **Prerequisite Ordering for Wall Openings**

**Supported Rule:**  
To generate `walls_with_openings`, the operation `resolve_door_positions` must be completed before `cut_openings`. This is inferred from trajectory **R14**, where `resolve_door_positions` (step 2) precedes `cut_openings` (step 3), and both are required to produce the final deliverable. The inventory in step 3 explicitly includes `door_positions` as a prerequisite for `cut_openings`.

**Observations:**  
- **R14, step 3** confirms `cut_openings` produces `walls_with_openings` only after `door_positions` is available.  
- **R14, step 2** shows `resolve_door_positions` generates the necessary input for `cut_openings`.  
- The starting_stock already includes `wall_solids`, so `cut_openings` does not require prior wall extrusion in this case.  

**Unresolved Cases:**  
- This rule applies to this instance but **does not establish a universal dependency** (e.g., scenarios with pre-defined openings might bypass `resolve_door_positions`).  
- The order of `trace_rooms` (step 1) and `resolve_door_positions` (step 2) is not explicitly tested here, though it aligns with logical workflow.  

**Alternative Explanations:**  
- If `door_positions` were derived from `room_boundaries` (via another tool not shown), the dependency chain might differ.  
- The success of `cut_openings` in R14 could depend on pre-existing `wall_solids` from starting_stock, not requiring `extrude_walls`.  

**Applicability:**  
Valid for workflows where door positions are model-coordinate-dependent and require explicit resolution before cutting. Not applicable if openings are defined externally or via alternative methods.
