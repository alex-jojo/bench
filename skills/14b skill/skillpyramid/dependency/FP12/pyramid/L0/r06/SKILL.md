---
name: dependency-fp12-r06
description: |
  Provisional Skill: Wall Model Assembly Workflow
---

### Provisional Skill: Wall Model Assembly Workflow

**Supported Rules:**
- **Prerequisite Order:** `stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (observed in trajectory R06, steps 1–4; failure at step 6 suggests `build_wall_footprints` is not a valid predecessor to `cut_openings`).
- **Inventory Dependency:** `cut_openings` requires `wall_solids` (produced by `extrude_walls`) and `door_positions` (produced by `resolve_door_positions`), both untested in this trajectory.

**Applicability:**
- The trajectory confirms that `build_wall_footprints` cannot be used to generate `walls_with_openings` directly (ruled out by irreversible failure in step 6).
- Untested possibility: `extrude_walls` → `resolve_door_positions` → `cut_openings` may be the correct path to `walls_with_openings`.

**Unresolved Cases:**
- No evidence confirms whether `extrude_walls` or `resolve_door_positions` is required for `cut_openings` (trajectory R06 did not execute these steps).
- Alternative explanations for failure: `build_wall_footprints` might depend on uncalibrated metrics (e.g., `east_metric`/`west_metric`), but this is speculative.
