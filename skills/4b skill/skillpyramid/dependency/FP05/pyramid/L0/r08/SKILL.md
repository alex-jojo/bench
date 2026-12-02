---
name: dependency-fp05-r08
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the required artifacts for `complete_model` were not fully generated, leading to publication rejection. The evidence rules out the possibility that `walls_with_openings` (from `cut_openings`) and `wall_solids` (from `extrude_walls`) were unnecessary, as their absence left critical components unaddressed. An untested possibility is whether `floor_slabs`, `wall_network`, and `door_positions` alone suffice for acceptance, but the task’s explicit requirement for "all scheduled door openings" implies missing steps like `cut_openings` and `extrude_walls`.  

**Supported Rules:**  
1. **Publication Rejection**: The `publish` tool requires all artifacts in `starting_stock` and intermediate outputs (e.g., `walls_with_openings`, `wall_solids`) to be present.  
2. **Single-Use Processing**: Repeating or skipping required tools (e.g., `cut_openings`, `extrude_walls`) voids the candidate, as seen in the rejected submission.  
3. **Incomplete Artifact Chain**: The absence of `walls_with_openings` (missing `cut_openings`) and `wall_solids` (missing `extrude_walls`) directly contradicts the task’s need for "full-height walls with openings."  

**Unresolved Cases:**  
- Whether `wall_network` and `door_positions` alone could satisfy "all scheduled door openings" without `walls_with_openings` or `wall_solids`.  
- If `split_axes` and `split_intersections` are sufficient for structural completeness without `extrude_walls`.  

**Citations:**  
- Trajectory `R08` steps 1–7, observations showing `walls_with_openings` and `wall_solids` missing.  
- `publish` rejection with `candidate_voided`: false, indicating incomplete processing.
