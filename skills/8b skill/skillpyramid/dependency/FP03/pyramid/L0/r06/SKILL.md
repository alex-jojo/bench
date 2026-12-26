---
name: dependency-fp03-r06
description: |
  Provisional Skill: **Door Position Resolution Dependency**
---

### Provisional Skill: **Door Position Resolution Dependency**

**Supported Rules:**  
1. **Required Output Absence:** The trajectory failed to produce `door_positions`, the deliverable target, despite completing steps that generated `assembled_plan`, `wall_axes`, and calibrated sheets. This establishes that **`resolve_door_positions` is a mandatory step** for the task, as its absence directly caused the publication rejection.  
2. **Order of Operations:** The sequence `calibrate_west_sheet → stitch_sheets → extract_wall_axes` is valid for assembling geometry but **does not inherently trigger door-position resolution**. Thus, `resolve_door_positions` must be explicitly called after wall-related operations (e.g., `extrude_walls` or `split_intersections`) to locate openings.  

**Untested Possibilities:**  
- **Alternative Predecessors:** It is untested whether `resolve_door_positions` could depend on outputs like `walls_with_openings` (from `cut_openings`) or `split_axes` (from `split_intersections`) instead of `wall_axes`.  
- **Tool Reusability:** The tool `resolve_door_positions` might require additional inputs (e.g., `door_schedule` or `model_coordinates`) not tracked in this trajectory.  

**Ruled Out Cases:**  
- **Redundant Steps:** The trajectory’s steps (calibration, stitching, axis extraction) are insufficient alone to satisfy the task, proving that **`resolve_door_positions` cannot be omitted**.  
- **Premature Publication:** Publishing before `door_positions` was generated (step 4) was invalid, confirming that **all required outputs must be present** for submission.  

**Preserved Alternatives:**  
- The exact dependencies of `resolve_door_positions` (e.g., whether `wall_solids` or `wall_network` is required) remain unresolved.  
- The role of `calibrate_mosaic` or `metric_mosaic` in aligning door positions is unexplored in this context.  

**Applicability:** This skill applies to tasks requiring door-position tables, emphasizing the necessity of explicitly invoking `resolve_door_positions` after wall geometry is fully defined.  

**Citations:** Trajectory R06 (FP03) observes the failure to produce `door_positions`, rejecting publication. The absence of `resolve_door_positions` in the workflow directly correlates with task failure.
