---
name: dependency-fp10-r03
description: |
  Provisional Skill: **Room Floor Slab Generation Workflow**
---

### Provisional Skill: **Room Floor Slab Generation Workflow**

**Supported Rules:**  
- To deliver `floor_slabs`, process `wall_axes` through `split_intersections` → `weld_endpoints` → `trace_rooms` to generate `room_boundaries` and `wall_network` as prerequisites.  
- `build_floor_slabs` requires `room_boundaries` and `wall_network` (confirmed via trajectory **R03**, steps 3–4).  

**Applicability:**  
- This sequence applies when starting with `assembled_plan`, `wall_axes`, and `source_sheets` (as in R03's starting_stock).  
- `split_intersections` and `weld_endpoints` are mandatory for structuring walls and rooms in this context.  

**Unresolved Cases:**  
- **Untested possibility:** Could `trace_rooms` be bypassed if `room_boundaries` are already present? (Not ruled out by evidence.)  
- **Evidence rules out:** Skipping `split_intersections` or `weld_endpoints` (R03’s steps 1–2 were required to produce `wall_network`, which `build_floor_slabs` depends on).  

**Trajectory Basis:**  
- **R03** confirms the workflow: `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`.  
- Observations show `room_boundaries` and `wall_network` are critical for `floor_slabs` (step 4 output).  

**Alternative Explanations Preserved:**  
- Other paths (e.g., using `metric_mosaic` directly) are not tested here.  
- The role of `assembled_plan` and `source_sheets` in this workflow remains unexplored.
