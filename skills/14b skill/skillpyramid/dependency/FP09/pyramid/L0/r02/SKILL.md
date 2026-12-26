---
name: dependency-fp09-r02
description: |
  Provisional Skill: Floor Slab Construction Workflow
---

### Provisional Skill: Floor Slab Construction Workflow

**Supported Rules**  
- **Calibration Dependency**: To produce `assembled_plan`, both `east_metric` (via `calibrate_east_sheet`) and `west_metric` (from starting_stock) are required.  
- **Axis Processing Chain**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` is a confirmed sequence to generate `room_boundaries`, a prerequisite for `build_floor_slabs`.  
- **Publication Requirement**: `publish` is valid only when `floor_slabs` is in the inventory, confirmed by the final step in trajectory R02.

**Applicability**  
This sequence applies to work orders requiring `floor_slabs` from enclosed rooms, given starting_stock includes `west_metric` and source_sheets. The steps assume no prior calibration of `metric_mosaic` or door positioning (`door_positions`), which were not required here.

**Unresolved Cases**  
- **Alternative Paths**: Untested whether `trace_rooms` could bypass `weld_endpoints` if `wall_network` is inferred directly from `split_axes`.  
- **Redundancy**: Evidence does not rule out skipping `split_intersections` if `wall_axes` are already non-intersecting.  

**Citations**  
- Trajectory R02 confirms the workflow from `calibrate_east_sheet` to `publish`.  
- Observations show `room_boundaries` are necessary for `build_floor_slabs` (step 6 → 7).  

**Note**  
This skill is provisional; a single trajectory does not establish universal dependencies.
