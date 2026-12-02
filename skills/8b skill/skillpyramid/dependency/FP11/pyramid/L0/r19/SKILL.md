---
name: dependency-fp11-r19
description: |
  Skill: Completing the Floor-Plan Model
---

### Skill: Completing the Floor-Plan Model  
**Supported Rules**:  
1. **Mandatory Steps**: To deliver a `complete_model`, the following must be executed in sequence:  
   - `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings`.  
   - `publish` requires all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) to be in the inventory.  

2. **Dependency Chain**:  
   - `resolve_door_positions` (produces `door_positions`) is prerequisite for `cut_openings` (produces `walls_with_openings`).  
   - `build_floor_slabs` (produces `floor_slabs`) must precede `publish` to fulfill the "room floors" requirement.  

**Observations from Trajectory R19**:  
- The trajectory failed because `floor_slabs` and `walls_with_openings` were missing at submission.  
- Steps up to `trace_rooms` were completed, but `build_floor_slabs` and `resolve_door_positions` were omitted.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `walls_with_openings` be generated without `resolve_door_positions` (e.g., via alternative tools or pre-existing data)?  
- **Evidence Rules Out**: The absence of `floor_slabs` and `walls_with_openings` directly invalidated the `publish` step, confirming these outputs are required.  

**Alternative Explanations**:  
- If `door_positions` were already available from an external source (not via `resolve_door_positions`), `cut_openings` might bypass that tool. However, the trajectory’s starting stock did not include such data.  
- The `calibrate_mosaic` tool (which produces `metric_mosaic`) was unused, but its necessity depends on whether calibration of the assembled plan (`assembled_plan`) was sufficient.  

**Applicability**: This skill applies to instances where the target deliverable explicitly requires both floor slabs and walls with openings. It does not establish an "always" rule but identifies critical missing steps in this case.
