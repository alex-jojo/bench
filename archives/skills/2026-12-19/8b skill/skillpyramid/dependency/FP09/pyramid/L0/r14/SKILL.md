---
name: dependency-fp09-r14
description: |
  Provisional Skill:
---

### Provisional Skill:  
**"To produce `walls_with_openings`, resolve door positions (`resolve_door_positions`), extrude walls (`extrude_walls`), and cut openings (`cut_openings`) in that sequence."**  

### Observations & Applicability:  
- **Established via trajectory R14 (FP09):**  
  - `resolve_door_positions` (step 3) provided `door_positions`, a prerequisite for `cut_openings`.  
  - `extrude_walls` (step 6) generated `wall_solids`, which were then modified by `cut_openings` (step 7) to produce `walls_with_openings`.  
  - The order of these steps is critical: door positions must be resolved before extruding walls (to align openings with the wall geometry), and walls must be extruded before cutting openings.  

- **Untested Possibilities:**  
  - Alternative workflows (e.g., resolving door positions after cutting openings) may exist but are not validated here.  
  - The role of `split_intersections` or `weld_endpoints` in this specific task remains unexplored.  

- **Evidence Rules Out:**  
  - Repeating `cut_openings` after `walls_with_openings` is invalid (single-use constraint).  
  - Missing inputs (e.g., `door_positions` before `cut_openings`) would void the process.  

### Notes:  
This skill is provisional and applies to cases where `walls_with_openings` is the target, but it does not preclude other valid sequences in different contexts.
