---
name: dependency-fp08-r06
description: |
  Provisional Skill: **Extrude Walls Before Cutting Openings**
---

### Provisional Skill: **Extrude Walls Before Cutting Openings**

**Supported Rules and Observations**  
- **Required Output**: `walls_with_openings` (target of task FP08).  
- **Critical Path**:  
  - `stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` (produces `wall_network`).  
  - **Missing Step**: `extrude_walls` (required to generate `wall_solids`, input for `cut_openings`).  
  - **Failure Cause**: Attempting `trace_rooms` (not required for `walls_with_openings`) led to irreversible voiding.  

**Applicability**  
- **Untested Possibility**: Whether `extrude_walls` can be applied directly to `wall_network` (observed in R06) to produce `wall_solids`.  
- **Evidence-Ruled-Out**: `trace_rooms` is unnecessary for this task and risks voiding the candidate.  

**Alternative Explanations**  
- The `wall_network` might require prior `extrude_walls` to generate solids before cutting openings.  
- `calibrate_mosaic` (applied to `assembled_plan`) is necessary to align metrics for subsequent operations.  

**Cited Trajectory**: R06 (failed attempt).  
**Action Plan**: After `wall_network`, use `extrude_walls` → `cut_openings` → `publish`.
