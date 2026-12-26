---
name: dependency-fp08-r12
description: |
  Skill: Floor Slab Construction Workflow
---

### Skill: Floor Slab Construction Workflow  
**Supported Rules**:  
1. **Dependence Chain**: To produce `floor_slabs`, the following steps must be completed in sequence:  
   - `weld_endpoints` → `wall_network`  
   - `build_wall_footprints` → `wall_footprints`  
   - `trace_rooms` → `room_boundaries`  
   - `build_floor_slabs` → `floor_slabs`  
   **Applicability**: Valid for trajectories where `assembled_plan`, `metric_mosaic`, `split_axes`, and `wall_axes` are in the starting stock.  

2. **Publication Requirement**: `publish` requires all intermediate outputs (`floor_slabs`, `room_boundaries`, `wall_network`, `wall_footprints`, etc.) to be present in the inventory.  

**Unresolved Cases**:  
- **Alternative Path**: Could `calibrate_east_sheet`/`calibrate_west_sheet` or `stitch_sheets` be prerequisites? The evidence rules these out here, as `metric_mosaic` and `assembled_plan` were already in the starting stock.  
- **Reordering**: Steps like `extract_wall_axes` or `split_intersections` are not explicitly used in this trajectory, but their absence does not invalidate the workflow.  

**Observations**:  
- Trajectory `R12` achieved success by following the above chain, with `process_score` increasing incrementally.  
- The final `publish` action was accepted (`task_success`: true), confirming the workflow’s validity for this instance.  

**Limitation**: This sequence does not generalize to all cases (e.g., workflows requiring sheet calibration or door position resolution).
