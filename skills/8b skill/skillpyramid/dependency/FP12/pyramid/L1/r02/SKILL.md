---
name: dependency-fp12-r02
description: |
  Cut openings after resolving door positions and extruding walls using reusable door position resolution
---

### Provisional Skill: **Cut Openings After Resolving Door Positions and Extruding Walls**

**Supported Rules:**  
1. **Cut Openings Dependency:** To produce `walls_with_openings`, the tool `cut_openings` must be applied **after** obtaining `wall_solids` (from `extrude_walls`) and `door_positions` (from `[reuse skill: resolve-door-positions | when: wall_network is available | provides: door_positions]`).  
   - **Applicability:** This is inferred from the trajectory’s failure to include `cut_openings` before publication, despite `wall_solids` and `door_positions` being available by Step 7.  
   - **Observations:** The trajectory’s Step 8 (`publish`) failed because `walls_with_openings` was missing, confirming the necessity of `cut_openings` for the deliverable.  

2. **Order of Operations:**  
   - `extrude_walls` → `[reuse skill: resolve-door-positions | when: wall_network is available | provides: door_positions]` → `cut_openings` → `publish`  
   - **Rationale:** The sequence ensures wall solids exist, door positions are resolved, and openings are cut before finalizing the deliverable.  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` implicitly modify `wall_solids` without `cut_openings`?  
  - **Evidence Rules Out:** The trajectory’s Step 7 includes `door_positions` but not `walls_with_openings`, and the `cut_openings` tool explicitly requires both `wall_solids` and `door_positions` as inputs.  
- **Tool Reusability:** Could `cut_openings` be applied earlier (e.g., after `split_intersections`)?  
  - **Evidence Supports:** The trajectory’s Step 6 produces `wall_solids`, and Step 7 produces `door_positions`, making them available for `cut_openings` at Step 8.  

**Citation:**  
- Trajectory `R02` (FP12) failed due to missing `walls_with_openings` at publication.  
- Step 7’s `available_outputs` confirms `wall_solids` and `door_positions` were present but unutilized.  

**Note:** This skill applies to instances where `walls_with_openings` is required, but does not generalize to cases where door positions are absent or wall solids are not extruded.
