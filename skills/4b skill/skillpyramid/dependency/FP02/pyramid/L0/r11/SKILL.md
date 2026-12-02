---
name: dependency-fp02-r11
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of tools `extract_wall_axes`, `split_intersections`, `weld_endpoints`, `trace_rooms`, and `build_floor_slabs` is required to generate `floor_slabs` when `assembled_plan` and `metric_mosaic` are available. This sequence ensures wall axes are extracted, intersections are split, endpoints are welded, rooms are traced, and slabs are built in order to meet the deliverable’s requirements.  

**Observations:**  
- **Confirmed Conditions:**  
  - `assembled_plan` and `metric_mosaic` are in the inventory (starting_stock).  
  - `wall_axes`, `split_axes`, `wall_network`, and `room_boundaries` are generated via the specified tools.  
  - `build_floor_slabs` produces `floor_slabs`, which is the required output.  
  - `publish` is called successfully after all artifacts are confirmed.  

- **Tested Possibility:**  
  The workflow successfully completes the task using the stated tools, confirming that the sequence is valid when `assembled_plan` and `metric_mosaic` are available.  

- **Untested Possibility:**  
  Alternative tools (e.g., `calibrate_east_sheet` or `calibrate_west_sheet`) are not required here, as the task depends on `assembled_plan` rather than individual fragments. This suggests that calibrating fragments may not be necessary in this instance, though it remains untested.  

**Alternative Explanations:**  
- The success of `build_floor_slabs` could depend on `room_boundaries` (from `trace_rooms`) or `wall_network` (from `weld_endpoints`), but the trajectory confirms both are used.  
- The absence of `east_metric` or `west_metric` does not invalidate the workflow, as the task relies on `assembled_plan` rather than individual fragments.  

**Rule:**  
If `assembled_plan` and `metric_mosaic` are available, the sequence `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is sufficient to produce `floor_slabs`.
