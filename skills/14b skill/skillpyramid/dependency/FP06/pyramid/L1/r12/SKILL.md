---
name: dependency-fp06-r12
description: |
  Provisional Skill: Floor Slab Fabrication Workflow
---

### Provisional Skill: Floor Slab Fabrication Workflow  
**Rule**: To deliver floor slabs for enclosed rooms, first construct the wall network via reuse reference, then build wall footprints (`build_wall_footprints`), trace room boundaries (`trace_rooms`), and finally construct floor slabs (`build_floor_slabs`). Submit only when `floor_slabs` is confirmed.  

**Applicability**:  
- **Observations from R12**: The trajectory successfully completed [reuse skill: wall-axis-network-construction | when: wall network needed | provides: wall_network] → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` in sequence, with each step's output enabling the next. The `floor_slabs` artifact was required for submission (`publish`).  
- **Dependencies**: [reuse skill: wall-axis-network-construction] (wall_network) → `build_wall_footprints` (wall_footprints) → `trace_rooms` (room_boundaries) → `build_floor_slabs` (floor_slabs).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `trace_rooms` be skipped if room boundaries are inferred from `assembled_plan` or `split_axes`? The evidence does not rule this out but does not confirm it either.  
- **Excluded Pathways**: Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) and sheet-stitching (`stitch_sheets`) were not needed here, as `assembled_plan` and `metric_mosaic` were already in `starting_stock`.  

**Constraints**: This rule applies only when `assembled_plan` and `metric_mosaic` are pre-existing (as in R12). Alternative workflows may exist for cases where these inputs are missing.
