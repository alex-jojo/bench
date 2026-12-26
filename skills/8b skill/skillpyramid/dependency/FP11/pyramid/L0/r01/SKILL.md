---
name: dependency-fp11-r01
description: |
  Skill: Sequential Processing for Floor Slab Construction
---

### Skill: Sequential Processing for Floor Slab Construction  
**Supported Rules**:  
1. **Dependency Chain**: To produce `floor_slabs`, the following steps must be completed in order:  
   - Calibrate both fragments (`calibrate_west_sheet`, `calibrate_east_sheet`) to generate `west_metric` and `east_metric`.  
   - Stitch fragments into an assembled plan (`stitch_sheets` → `assembled_plan`).  
   - Extract wall axes (`extract_wall_axes` → `wall_axes`).  
   - Split axes at intersections (`split_intersections` → `split_axes`).  
   - Weld endpoints into a wall network (`weld_endpoints` → `wall_network`).  
   - Trace enclosed rooms (`trace_rooms` → `room_boundaries`).  
   - Build floor slabs using room boundaries (`build_floor_slabs` → `floor_slabs`).  
   - Publish the final deliverable (`publish`).  

2. **Inventory Validation**: Each step relies on outputs from prior operations. For example, `stitch_sheets` requires `east_metric` and `west_metric` (from step 1), and `trace_rooms` depends on `assembled_plan` (from step 2).  

**Applicability**:  
- Valid for work orders requiring `floor_slabs` as the target output, with starting stock including at least one fragment calibration (`east_metric` or `west_metric`).  
- Assumes no missing intermediate steps (e.g., `calibrate_east_sheet` is implicitly assumed to be completed via starting stock).  

**Unresolved Cases**:  
- **Alternative Path**: Could `calibrate_mosaic` replace `stitch_sheets` in some workflows? The evidence rules this out here, as `assembled_plan` is explicitly required for `trace_rooms`.  
- **Missing Inputs**: If `room_boundaries` were absent, `build_floor_slabs` would fail, but this trajectory shows it is always preceded by `trace_rooms`.  

**Citations**:  
- Trajectory `R01` demonstrates the full dependency chain with `process_score` increasing incrementally (0.125 → 1.0), confirming each step’s necessity.  
- Terminal `task_success`: True, validating the sequence’s correctness for this instance.  

**Note**: This skill does not generalize to all scenarios (e.g., workflows without fragment calibration). Always verify inventory completeness before proceeding.
