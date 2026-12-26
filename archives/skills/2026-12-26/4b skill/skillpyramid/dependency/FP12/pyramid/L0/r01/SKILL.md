---
name: dependency-fp12-r01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The `resolve_door_positions` tool is applicable when the required output is `door_positions`, as demonstrated by the trajectory where it was executed after preparing wall axes, split intersections, and wall networks. The successful publication of `door_positions` confirms its validity in this context.  

**Observed Conditions:**  
- The `resolve_door_positions` step was executed and produced `door_positions`, which was confirmed in the final inventory.  
- The workflow relied on prior steps (e.g., `split_intersections`, `weld_endpoints`, `trace_rooms`) to generate the necessary inputs for door positioning.  
- The `calibrate_mosaic` step was used early, but individual sheet calibrations (`calibrate_east_sheet`, `calibrate_west_sheet`) were not required here.  

**Untested Possibility:**  
The trajectory did not test whether calibrating individual sheets (e.g., `calibrate_east_sheet`) could replace `calibrate_mosaic` for generating `metric_mosaic` or `door_positions`.  

**Ruled-Out Explanation:**  
The `calibrate_mosaic` tool was not used in parallel with individual sheet calibrations, and there is no evidence that splitting axes or welding endpoints would fail if omitted in other scenarios.  

**Alternative Explanations:**  
- `door_positions` could theoretically depend on `wall_solids` or `wall_footprints` if not derived from axes/networks.  
- The `stitch_sheets` tool was not used, but the `assembled_plan` was already present in the starting stock, so its absence does not invalidate the workflow.  

**Applicability Notes:**  
This skill assumes that wall axes and network preparations are completed before resolving door positions. It does not address cases where door positions might rely on unprocessed wall data.
