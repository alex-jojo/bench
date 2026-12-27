---
name: dependency-fp05-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that the required output **"walls_with_openings"** is achieved by sequentially executing **split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings**, followed by **publish**. This sequence ensures the walls are properly structured, axes are split, endpoints are welded, and openings are cut as specified.  

**Observations:**  
- **Tested Rule:** The required output **"walls_with_openings"** is directly produced by the **cut_openings** tool when its inputs (wall_solids, door_positions, and split_axes) are available.  
- **Evidence-Ruled-Out Possibility:** The **calibrate_mosaic** tool (producing "metric_mosaic") is unnecessary here, as the task does not require calibration of the assembled plan.  
- **Untested Possibility:** An alternative path might involve **stitch_sheets** (producing "assembled_plan") before **cut_openings**, but the trajectory does not test this. The current path relies on pre-existing "assembled_plan" from starting_stock.  
- **Alternative Explanation:** The **weld_endpoints** step could theoretically be skipped if wall_network is already present, but the trajectory explicitly uses it to ensure coherence.  

**Applicability:**  
This skill applies to work orders requiring walls with scheduled openings, provided the starting_stock includes "assembled_plan" and the necessary intermediate outputs. The sequence is validated by the terminal **task_success** of the trajectory.
