---
name: dependency-fp01-r12
description: |
  Provisional Skill: Floor Slab Fabrication Workflow
---

### Provisional Skill: Floor Slab Fabrication Workflow

**Supported Rule**:  
To deliver floor slabs for enclosed rooms, first assemble the plan by stitching fragments (`stitch_sheets`), process wall geometry (extract axes → split intersections → weld endpoints), trace room boundaries (`trace_rooms`), then build slabs (`build_floor_slabs`). This sequence ensures room boundaries are defined before slab generation.

**Applicability**:  
- **Required Inputs**: Starting stock must include `east_metric`, `west_metric`, and `source_sheets` (as in trajectory R12).  
- **Dependencies**: `trace_rooms` requires `split_axes` and `wall_network` (produced by prior steps).  
- **Submission**: `publish` is valid only after `floor_slabs` is in inventory.  

**Unresolved Cases**:  
- **Untested Alternatives**: Calibration of the assembled plan (`calibrate_mosaic`) or individual fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) was not required here, but their necessity in other cases remains untested.  
- **Alternative Paths**: The trajectory did not test whether `trace_rooms` could bypass `split_intersections` or `weld_endpoints` if wall geometry were preprocessed differently.  

**Evidence**:  
- Trajectory R12 successfully produced `floor_slabs` after `trace_rooms` (step 5 → step 6).  
- Reuse of `assembled_plan` (from `stitch_sheets`) and `wall_network` (from `weld_endpoints`) implies these are prerequisites for room boundary detection.  

**Limitations**:  
This rule applies to this instance’s configuration. Other cases (e.g., missing metrics, unaligned fragments) may require calibration steps or different tool ordering.
