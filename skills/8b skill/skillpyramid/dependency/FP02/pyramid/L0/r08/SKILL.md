---
name: dependency-fp02-r08
description: |
  Skill: **Floor Slabs Construction as a Required Precondition for Publication**
---

### Skill: **Floor Slabs Construction as a Required Precondition for Publication**  
**Applicability**: When the target deliverable includes "room floors and walls with all scheduled door openings," and the starting_stock lacks explicit floor slab artifacts, **`build_floor_slabs` must be executed before `publish`**.  

**Observations**:  
- The trajectory (R08) completed all wall-related steps (axes extraction, intersections splitting, wall extrusion, door positioning, and openings cutting) but omitted `build_floor_slabs`.  
- The final `publish` action was rejected, implying the `complete_model` required floor slabs (missing from the inventory).  
- The starting_stock included `source_sheets`, `assembled_plan`, and `metric_mosaic` but not `floor_slabs`, which are explicitly produced by `build_floor_slabs`.  

**Untested Possibility**:  
- The `complete_model` might require additional steps (e.g., calibrating fragments or tracing rooms) not addressed in this trajectory.  

**Evidence Rules Out**:  
- Omitting `build_floor_slabs` directly caused the publication rejection, confirming floor slabs are a mandatory component of the deliverable.  

**Alternative Explanations**:  
- The `complete_model` might depend on other untried steps (e.g., `trace_rooms` or `calibrate_mosaic`), but this trajectory’s failure isolates `build_floor_slabs` as the critical missing link.  

**Citation**: Trajectory R08 (FP02) demonstrates that without `build_floor_slabs`, the `complete_model` cannot be fulfilled, even if all wall and door steps are completed.
