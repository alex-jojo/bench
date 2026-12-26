---
name: dependency-fp12-r02
description: |
  Provisional Skill: **Cut Openings After Door Position Resolution**
---

### Provisional Skill: **Cut Openings After Door Position Resolution**

**Supported Rules:**  
1. **Required Sequence:** To produce `walls_with_openings`, the `cut_openings` tool must be applied **after** `resolve_door_positions` (to locate openings) and `extrude_walls` (to generate wall solids).  
   - **Applicability:** This sequence is necessary when the target deliverable explicitly requires walls with scheduled openings.  
   - **Observation:** In trajectory `R02`, `resolve_door_positions` (step 7) and `extrude_walls` (step 6) were completed, but `cut_openings` was omitted. The final `publish` failed because `walls_with_openings` was missing from the inventory.  

2. **Dependency Check:** The `cut_openings` tool requires `door_positions` (to define opening locations) and `wall_solids` (the base wall structure).  
   - **Applicability:** Valid only when both inputs are confirmed in the inventory.  
   - **Observation:** In `R02`, `door_positions` (step 7) and `wall_solids` (step 6) were present, making `cut_openings` a valid next step.  

**Unresolved Cases:**  
- **Alternative Path:** Could `walls_with_openings` be generated via another tool (e.g., `calibrate_mosaic`)? No, as no other tool in the inventory produces this output.  
- **Untested Possibility:** If `cut_openings` were applied in `R02`, would it resolve the publication failure? The evidence rules out this possibility because the trajectory ended without attempting it.  

**Caveats:**  
- A single failure (e.g., `publish` rejection) does not confirm `cut_openings` is always required. It only establishes that its absence caused a specific failure in this instance.  
- The skill assumes `cut_openings` is the only pathway to `walls_with_openings`, but alternative workflows (e.g., modifying `extrude_walls` directly) are not ruled out.  

**Citation:** Trajectory `R02` (steps 1–8) confirms the necessity of `cut_openings` for the target deliverable, as its absence led to a rejected publication.
