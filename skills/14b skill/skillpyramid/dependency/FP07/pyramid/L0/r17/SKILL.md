---
name: dependency-fp07-r17
description: |
  Provisional Skill: Wall Opening Workflow
---

### Provisional Skill: Wall Opening Workflow

**Supported Rules:**
- To deliver `walls_with_openings`, the sequence **`build_wall_footprints → weld_endpoints → extrude_walls → resolve_door_positions → cut_openings`** is required. This is inferred from the failure in trajectory R17, where `publish` was attempted without completing these steps. The required output `walls_with_openings` depends on `cut_openings`, which necessitates `door_positions` (from `resolve_door_positions`) and `wall_solids` (from `extrude_walls`).

**Applicability:**
- This rule applies when the starting_stock includes `assembled_plan` (via `stitch_sheets`) and `east_metric`/`west_metric` (via calibration). The trajectory R17 demonstrates that omitting `build_wall_footprints` or `resolve_door_positions` prevents fulfillment of the target output.

**Unresolved Cases:**
- Alternative paths to `walls_with_openings` are not ruled out. For example, if `wall_footprints` could be derived from `room_boundaries` (via `trace_rooms`) or `wall_axes` (via `split_intersections`), but this was untested in R17. The evidence does not confirm whether `build_wall_footprints` is strictly necessary or if other tools (e.g., `trace_rooms`) could substitute.

**Cited Trajectory:**
- R17 failed at `publish` due to missing `walls_with_openings`, confirming that intermediate steps like `cut_openings` and its dependencies were unexecuted.
