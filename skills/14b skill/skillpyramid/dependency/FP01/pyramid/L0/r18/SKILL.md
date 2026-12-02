---
name: dependency-fp01-r18
description: |
  Provisional Skill: Wall Model Construction Workflow
---

### Provisional Skill: Wall Model Construction Workflow

**Supported Rules**  
1. **Sequence Dependency**: To produce `walls_with_openings`, the following steps are required in order:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - *Observation*: Trajectory R18 confirms this sequence successfully generates `walls_with_openings` (step 6) with no irreversibility failures.  

2. **Input Availability**:  
   - `split_intersections` requires `wall_axes` (present in starting_stock).  
   - `resolve_door_positions` depends on `assembled_plan` (from starting_stock).  
   - *Observation*: Starting_stock includes prerequisites for the first steps, avoiding voided candidates.  

3. **Submission Timing**:  
   - `publish` must be called only after `walls_with_openings` is confirmed in available_outputs (step 7).  
   - *Observation*: Trajectory R18 ends with successful publication after all required artifacts are present.  

**Unresolved Cases**  
- **Alternative Paths**: No evidence rules out reordering `split_intersections`/`weld_endpoints` with `build_wall_footprints` (e.g., could `build_wall_footprints` use `wall_axes` directly?).  
- **Redundancy**: Unused starting_stock items (`east_metric`, `west_metric`) may have alternate roles not tested here.  

**Applicability**  
This workflow applies to instances requiring `walls_with_openings` from `assembled_plan` and calibrated fragments. Test cases with missing `wall_axes` or conflicting `door_positions` would require divergence.  

**Cited Trajectory**  
- R18: Confirmed sequence and submission logic.
