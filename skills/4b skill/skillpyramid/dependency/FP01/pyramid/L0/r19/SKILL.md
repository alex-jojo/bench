---
name: dependency-fp01-r19
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the `complete_model` requires both `floor_slabs` and `door_positions` to be generated, as their absence led to the rejection of the publication. The steps taken (calibrate sheets, stitch, extract axes, split intersections, weld endpoints) produce `assembled_plan`, `wall_network`, and intermediate axes but fail to include floor slabs or door positions, which are critical for the deliverable.

**Observations:**  
- **Confirmed:** `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, `west_metric` are available.  
- **Missing:** `floor_slabs` (required for floors) and `door_positions` (required for openings) are not in the final inventory.  

**Untested Possibility vs. Ruled Out:**  
- **Ruled Out:** The `complete_model` is not achievable without `floor_slabs` and `door_positions`, as evidenced by the publication rejection.  
- **Untested:** Whether reordering steps (e.g., `build_floor_slabs` before `stitch_sheets` or `resolve_door_positions` after `weld_endpoints`) could resolve the rejection.  

**Alternative Explanations:**  
- The rejection might also stem from incomplete calibration of the mosaic (`metric_mosaic`) or unresolved intersections in `split_axes`, though these are not explicitly flagged in the observations.  
- The `resolve_door_positions` tool was not used, leaving door openings unlocalized, which could be a root cause.  

**Applicability:**  
The skill applies to workflows where `floor_slabs` and `door_positions` are mandatory outputs for the `complete_model`, requiring explicit generation via `build_floor_slabs` and `resolve_door_positions` before publication.
