---
name: dependency-fp06-r14
description: |
  Skill: Sequential Processing for Complete Model Assembly with Reused Wall Preparation
---

### Skill: Sequential Processing for Complete Model Assembly with Reused Wall Preparation  
**Supported Rules**:  
1. **Dependency Chain**:  
   - [reuse skill: wall-preparation-sequence | when: wall preparation required | provides: wall_network, walls_with_openings]  
   - `trace_rooms` → `build_floor_slabs` → `publish`  

2. **Publication Threshold**:  
   - `publish` requires all outputs in the final inventory: `floor_slabs`, `walls_with_openings`, `room_boundaries`, `metric_mosaic`, and `assembled_plan`.  

**Applicability**:  
- Valid when starting_stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`.  
- Assumes wall preparation is handled by the reused sequence, so `split_axes`, `wall_axes`, and calibration tools are not needed.  

**Unresolved Cases**:  
- **Alternative Paths**: Could `trace_rooms` or `build_floor_slabs` be reordered? The evidence does not test this, so the sequence here is provisional.  

**Observations**:  
- Trajectory R14’s success confirms the dependency chain and publication criteria.  
- The reused wall preparation sequence handles all structural wall workflows.  

**Caveats**:  
- This sequence assumes starting_stock completeness and does not account for missing tools (e.g., `split_intersections` could affect `wall_network` quality).  
- A failed episode might retain partial outputs (e.g., `wall_solids` without `cut_openings`), but this case does not test such scenarios.
