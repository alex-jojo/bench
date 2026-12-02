---
name: dependency-fp06-r18
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of processing tools `build_wall_footprints`, `extrude_walls`, and `cut_openings` is required to generate `walls_with_openings` when starting with `wall_footprints`, `wall_network`, and `split_axes`.  

**Observed Rules:**  
1. **Dependency Chain:** `cut_openings` produces `walls_with_openings` only when applied to `wall_solids` (from `extrude_walls`), which itself requires `wall_footprints` (from `build_wall_footprints`).  
2. **Publication Condition:** `publish` is triggered only when `walls_with_openings` is in the confirmed inventory, which occurs after all prior steps.  

**Untested Possibility:**  
Could `walls_with_openings` be generated via a different tool (e.g., `split_intersections` or `stitch_sheets`) without explicitly using `cut_openings`? The trajectory does not test this alternative pathway.  

**Evidence-Ruled-Out Case:**  
`cut_openings` cannot produce `walls_with_openings` without prior `wall_solids`, as the trajectory’s success relies on the explicit sequence of `extrude_walls` → `cut_openings`.  

**Alternative Explanation:**  
The success of the task depends on the ordered application of tools, not on the presence of other outputs like `assembled_plan` or `metric_mosaic`, which are unused in this instance.
