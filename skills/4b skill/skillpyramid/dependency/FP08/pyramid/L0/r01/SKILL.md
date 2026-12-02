---
name: dependency-fp08-r01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
**Resolve Door Positions**  
**Applicability:**  
The tool `resolve_door_positions` is used to locate scheduled openings (door positions) in model coordinates, requiring preprocessed wall axes, split intersections, and a wall network. The trajectory confirms this tool produces `door_positions` (step 7) after steps that establish wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and welded endpoints (`weld_endpoints`). The final `publish` action succeeds when `door_positions` is confirmed in `available_outputs`, validating this tool’s role in meeting the target output.  

**Tested Possibility:**  
The sequence of tools (`calibrate_mosaic`, `extract_wall_axes`, `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `trace_rooms`, `resolve_door_positions`) is confirmed to generate `door_positions` without voiding candidates, as no irreversible failures occurred in the trajectory.  

**Untested Possibility:**  
An alternative tool (e.g., `cut_openings` or `extrude_walls`) might resolve door positions if wall solids or openings were directly available earlier, but the trajectory does not include such a scenario. The current evidence rules out this possibility because `resolve_door_positions` was the only tool explicitly called for this task.  

**Alternative Explanation:**  
The success of `resolve_door_positions` depends on the preexisting `wall_network` and `split_axes`, which are derived from earlier steps. Without these, the tool’s output would be invalid. The trajectory’s success confirms that the required dependencies were met, but other dependency orders (e.g., `trace_rooms` before `split_intersections`) could theoretically also work, though this was not tested here.
