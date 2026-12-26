---
name: dependency-fp10-r08
description: |
  Provisional Skill: Wall Model Assembly Sequence
---

### Provisional Skill: Wall Model Assembly Sequence

**Supported Rules:**
- **Post-Weld Endpoint Processing:** After obtaining `wall_network` (via `weld_endpoints`), the next step must be `extrude_walls` to generate `wall_solids`, not `build_wall_footprints`. The attempt to use `build_wall_footprints` in trajectory R08 caused irreversible failure, confirming this invalid transition.
- **Calibration Dependency:** Calibrating the assembled drawing (`calibrate_mosaic`) is required before extracting wall axes (`extract_wall_axes`). This is evident from R08's successful sequence: `stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes`.
- **Opening Cutting Prerequisites:** To cut openings (`cut_openings`), both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) are required. These steps were untested in R08 but inferred as necessary for the final `walls_with_openings` output.

**Unresolved Cases:**
- **Fragment Calibration Necessity:** Whether `calibrate_east_sheet`/`calibrate_west_sheet` is redundant when `calibrate_mosaic` is used remains untested. The evidence does not rule out their necessity in other configurations.
- **Alternative Paths to `wall_solids`:** No evidence confirms if `build_wall_footprints` could ever produce `wall_solids` (the tool's description implies it produces `wall_footprints`, not `wall_solids`).

**Applicability:**
This skill applies to tasks requiring `walls_with_openings` when starting from fragmented sheets. Prioritize `stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`. Avoid `build_wall_footprints` after `wall_network`.

**Cited Trajectory:**
- R08: Failed attempt to use `build_wall_footprints` after `wall_network` (step 6).
