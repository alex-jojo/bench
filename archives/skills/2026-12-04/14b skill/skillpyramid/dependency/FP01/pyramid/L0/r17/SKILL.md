---
name: dependency-fp01-r17
description: |
  Provisional Skill: **Wall Opening Workflow Dependency**
---

### Provisional Skill: **Wall Opening Workflow Dependency**

**Supported Rule:**  
To produce `walls_with_openings`, the sequence `extrude_walls → resolve_door_positions → cut_openings` is required. This is inferred from the failure of the trajectory, where `publish` was attempted without `walls_with_openings` (which depends on `cut_openings`). The trajectory shows that `split_axes` and `assembled_plan` were completed, but no steps toward wall solids or openings were executed.

**Applicability:**  
- **Required for Success:** `extrude_walls` (to generate `wall_solids`), `resolve_door_positions` (to locate openings), and `cut_openings` (to finalize `walls_with_openings`) must precede `publish`.  
- **Current Inventory Limitations:** The starting stock included `east_metric` and `source_sheets`, but not `wall_solids` or `door_positions`, which are prerequisites for `cut_openings`.

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `stitch_sheets` or `split_intersections` could be skipped if `assembled_plan` is otherwise available (not ruled out by this trajectory).  
- **Ruled Out:** Skipping `extrude_walls` or `cut_openings` to reach `walls_with_openings` (evidenced by the failed `publish` attempt).

**Unresolved Cases:**  
This single trajectory does not confirm whether alternative paths (e.g., reordering `trace_rooms` or `build_wall_footprints`) could satisfy dependencies. Further evidence is needed to generalize beyond this instance.  

**Cited Trajectory:** R17 (failed `publish` due to missing `walls_with_openings`).
