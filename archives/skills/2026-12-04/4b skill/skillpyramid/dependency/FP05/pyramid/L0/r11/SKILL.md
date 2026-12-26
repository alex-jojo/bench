---
name: dependency-fp05-r11
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The `resolve_door_positions` tool is applicable when wall axes (`wall_axes`) and split axes (`split_axes`) are available, as demonstrated in trajectory `R11`. This tool directly produces `door_positions` by locating scheduled openings in model coordinates, fulfilling the work order’s target.  

**Observations:**  
- **Confirmed Applicability:** The tool was executed in step 4 of `R11`, producing `door_positions` after prior steps (e.g., `extract_wall_axes`, `split_intersections`, `weld_endpoints`) provided necessary inputs.  
- **Inventory State:** After step 4, `door_positions` was in `available_outputs`, enabling successful `publish` in step 5.  

**Tested vs. Untested Possibilities:**  
- **Tested:** `resolve_door_positions` is the only tool that produces `door_positions`, confirming its necessity for this task.  
- **Untested:** Alternative methods (e.g., deriving door positions from `assembled_plan` or `wall_network` directly) are not ruled out but lack evidence in this trajectory.  

**Alternative Explanations:**  
- `door_positions` could theoretically be inferred from `wall_network` or `assembled_plan`, but the trajectory explicitly uses `resolve_door_positions`, which is the designated tool for this output.  
- The success of `publish` depends on `door_positions` being in `available_outputs`, which was achieved via the tested workflow.  

**Rules Preserved:**  
- `resolve_door_positions` requires `wall_axes` and `split_axes` (confirmed in `R11`).  
- `publish` is only valid when all required outputs (e.g., `door_positions`) are confirmed in `available_outputs`.
