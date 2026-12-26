---
name: dependency-fp08-r08
description: |
  Provisional Skill: `build_floor_slabs` is required to produce `floor_slabs` for the deliverable.
---

### Provisional Skill: `build_floor_slabs` is required to produce `floor_slabs` for the deliverable.

**Observations from Trajectory R08:**  
- The starting inventory included `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes`, but not `floor_slabs`.  
- Steps executed: `split_intersections` → `split_axes`, `weld_endpoints` → `wall_network`, `build_wall_footprints` → `wall_footprints`.  
- The `publish` action failed because `floor_slabs` were not in the confirmed inventory.  

**Supported Rules:**  
- To deliver `floor_slabs`, the `build_floor_slabs` tool must be executed (not tested in this trajectory).  
- Intermediate steps like `split_intersections`, `weld_endpoints`, and `build_wall_footprints` are insufficient for the deliverable.  

**Untested Possibility:**  
- Whether `build_floor_slabs` requires prior steps like `trace_rooms` to identify room boundaries (not confirmed here).  

**Evidence Rules Out:**  
- The assumption that `wall_footprints` or `wall_network` alone suffice for `floor_slabs`.  

**Alternative Explanations Preserved:**  
- The failure might also depend on missing inputs (e.g., room boundaries from `trace_rooms`) or uncalibrated metrics (e.g., `metric_mosaic`).  

**Applicability:**  
- This skill applies to tasks requiring `floor_slabs` when `build_floor_slabs` is untested but logically necessary.
