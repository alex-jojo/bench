---
name: dependency-fp08-r09
description: |
  Skill: Completing the Floor-Plan Model
---

### Skill: Completing the Floor-Plan Model  
**Supported Rules:**  
1. **Extrude Walls Before Cutting Openings:** To produce `walls_with_openings`, the intermediate output `wall_solids` (from `extrude_walls`) is required. This step was omitted in the trajectory, leaving `walls_with_openings` ungenerated.  
2. **Door Position Resolution Precedes Openings:** `resolve_door_positions` (step 6) produces `door_positions`, but without `wall_solids`, `cut_openings` cannot execute. The trajectory incorrectly assumes `door_positions` alone suffice for openings.  
3. **Publication Dependency:** The `publish` tool requires `complete_model`, which depends on `walls_with_openings`. The rejection confirms this artifact was missing.  

**Applicability:**  
- **Mandatory Steps:** `extrude_walls` → `cut_openings` → `walls_with_openings` must precede `publish`.  
- **Ordering Constraint:** `resolve_door_positions` must occur before `cut_openings` to align openings with wall geometry.  

**Unresolved Cases:**  
- **Alternative Path:** Could `wall_solids` be derived from existing outputs (e.g., `wall_footprints`)? The trajectory’s omission of `extrude_walls` rules out this possibility.  
- **Missing Artifact:** The trajectory lacks `wall_solids`, making `cut_openings` infeasible.  

**Cited Evidence:**  
- Trajectory `R09` failed at `publish` due to absence of `walls_with_openings` (step 7).  
- `cut_openings` was never executed, despite `door_positions` being available.  
- `extrude_walls` was not called, leaving `wall_solids` ungenerated.  

**Note:** This skill applies to instances where `wall_solids` and `walls_with_openings` are required for `complete_model`. A single example (R09) does not establish universal rules but highlights critical dependencies.
