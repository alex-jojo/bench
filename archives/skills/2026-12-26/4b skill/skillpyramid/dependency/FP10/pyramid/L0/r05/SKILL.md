---
name: dependency-fp10-r05
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence `build_wall_footprints → extrude_walls → cut_openings` reliably produces `walls_with_openings` when the required output is "walls with all scheduled openings cut."  

**Observations:**  
- **Confirmed Conditions:**  
  - `cut_openings` directly generates `walls_with_openings` (step 3) after `extrude_walls` (step 2) and `build_wall_footprints` (step 1).  
  - `walls_with_openings` is confirmed in `available_outputs` before `publish` (step 4).  
  - The workflow aligns with the target deliverable, as `cut_openings` is explicitly designed for this purpose.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `walls_with_openings` be achieved via an alternative tool (e.g., `split_intersections` or `weld_endpoints`)? The tools list no other operation producing `walls_with_openings`, so this remains untested.  
- **Ruled Out:** `walls_with_openings` cannot be generated without `cut_openings`, as no other tool in the inventory produces this output.  

**Alternative Explanations:**  
- The success of `cut_openings` depends on prior steps (`extrude_walls` and `build_wall_footprints`) being completed, which are validated in the trajectory.  
- The absence of errors (e.g., `irreversible_failure`) confirms the validity of the sequence, though alternative workflows (e.g., skipping `build_wall_footprints`) are not explored.  

**Applicability:**  
This skill applies to work orders requiring `walls_with_openings` as the deliverable, provided the necessary preconditions (e.g., `wall_solids` and `wall_footprints`) are already in the inventory.
