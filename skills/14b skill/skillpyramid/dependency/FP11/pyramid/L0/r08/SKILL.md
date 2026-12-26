---
name: dependency-fp11-r08
description: |
  Provisional Skill: Wall Model Assembly Workflow
---

### Provisional Skill: Wall Model Assembly Workflow

**Supported Rules:**
- **Stitching and Calibration First:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) is required to produce an `assembled_plan` before wall-axis extraction.
- **Axis Processing Order:** Extract wall axes (`extract_wall_axes`) → split intersections (`split_intersections`) → weld endpoints (`weld_endpoints`) to form a `wall_network` (Trajectory R08, Steps 3–6).
- **Critical Dependency:** `walls_with_openings` (target output) requires **both** `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`). These must be completed **before** `cut_openings`.

**Applicability:**
- The trajectory confirms that `build_wall_footprints` (Step 7) failed because it was executed **before** `extrude_walls` and `resolve_door_positions`, which are prerequisites for `cut_openings`. The evidence rules out using `build_wall_footprints` as a direct precursor to `walls_with_openings`.

**Untested Possibility:**
- Alternative paths involving `extrude_walls` → `resolve_door_positions` → `cut_openings` (without `build_wall_footprints`) remain untested in this instance but are logically required to satisfy the target output.

**Unresolved Cases:**
- The role of `wall_footprints` in this workflow is ambiguous. While the trajectory voids the candidate when using it, its necessity or redundancy cannot be confirmed without further testing.
