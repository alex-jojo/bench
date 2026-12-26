---
name: dependency-fp09-r19
description: |
  Provisional Skill: Assemble Plan and Process Axes for Model Preparation
---

### Provisional Skill: Assemble Plan and Process Axes for Model Preparation  
**Supported Rule**: Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) produces an `assembled_plan`. Extracting and splitting wall axes (`extract_wall_axes`, `split_intersections`) is a prerequisite for structural modeling but does not suffice for publication.  

**Applicability**:  
- Observations (Trajectory R19):  
  - `assembled_plan`, `split_axes`, and `wall_axes` were confirmed in inventory after steps 2–4.  
  - Publication failed (`task_success: false`) despite these outputs, indicating missing dependencies for `complete_model`.  

**Untested Possibility**:  
- Building floor slabs (`build_floor_slabs`) and extruding walls (`extrude_walls`) with openings (`cut_openings`) may be required to fulfill the `complete_model` target.  

**Evidence-Ruled-Out Cases**:  
- The `assembled_plan` and `split_axes` alone (confirmed in R19) are insufficient for publication.  
- Reordering operations like `stitch_sheets` before axis extraction does not bypass the need for structural components.  

**Unresolved Cases**:  
- Whether `trace_rooms` or `weld_endpoints` are required for wall/floor integration remains untested.  
- The exact publication criteria for `complete_model` (e.g., dependencies on `floor_slabs` vs. `walls_with_openings`) are not fully specified.  

**Cited Trajectory**: R19 (failed publication after axis processing).
