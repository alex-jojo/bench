---
name: dependency-fp06-r18
description: |
  **Skill:**
---

**Skill:**  
The sequence of `extrude_walls` followed by `cut_openings` is required to generate `walls_with_openings` when starting with `wall_solids` and `door_positions`.  

**Observations Establish:**  
- `extrude_walls` produces `wall_solids`, which are used as input for `cut_openings`.  
- `cut_openings` directly produces the required output `walls_with_openings` when given `wall_solids` and `door_positions`.  
- The trajectory successfully completes the work order via these steps, confirming their validity in this context.  

**Tested vs. Untested:**  
- **Tested (evidence rules out):** Alternative paths (e.g., calibrating fragments before extruding walls) are unnecessary here, as the trajectory achieves the goal without them.  
- **Untested (possible):** Whether `split_axes` or `stitch_sheets` could replace `cut_openings` in this scenario remains unverified.  

**Alternative Explanations:**  
- `walls_with_openings` might rely on `wall_network` instead of `wall_solids`, but the trajectory uses `wall_solids` directly.  
- The success of `cut_openings` could depend on `source_sheets` or `metric_mosaic`, but these are not explicitly cited in the steps.  

**Applicability:**  
This skill applies when the required output is `walls_with_openings`, starting stock includes `wall_solids` and `door_positions`, and the goal is to cut openings in walls. Unresolved cases involve potential dependencies on untested tools like `split_intersections` or `calibrate_mosaic`.
