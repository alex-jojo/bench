---
name: dependency-fp12-r08
description: |
  Provisional Skill: **Floor Slab Construction Sequence**
---

### Provisional Skill: **Floor Slab Construction Sequence**

**Supported Rules:**  
1. **Precedence of Room Boundaries:** To generate `floor_slabs`, `trace_rooms` must complete first to define room boundaries.  
2. **Critical Tool Selection:** After `trace_rooms`, `build_floor_slabs` is required, not `build_wall_footprints`.  
3. **Dependency Chain:** `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`.  

**Applicability:**  
This sequence applies when the starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes`. The required output `floor_slabs` must be explicitly produced via `build_floor_slabs`, not `build_wall_footprints`.  

**Unresolved Cases:**  
- **Alternative Path:** If `build_wall_footprints` is mistakenly used (as in trajectory R08), the output `floor_slabs` is missing, leading to publication rejection. This rules out `build_wall_footprints` as a valid substitute for `build_floor_slabs` in this context.  
- **Missing Steps:** The trajectory omitted `build_floor_slabs`, highlighting that this step is critical for task success.  

**Citation:**  
Trajectory R08 (FP12) demonstrates that omitting `build_floor_slabs` and using `build_wall_footprints` instead results in a failed publication. This confirms the necessity of `build_floor_slabs` for the required deliverable.  

**Note:** This skill does not establish an "always" rule; alternative workflows (e.g., different tool orders) may exist but are not tested here.
