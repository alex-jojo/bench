---
name: dependency-fp09-r17
description: |
  Provisional Skill: Wall Model Assembly Workflow
---

### Provisional Skill: Wall Model Assembly Workflow

**Supported Rules:**
1. **Calibration and Stitching Precedence**  
   - Calibrating fragments (`calibrate_west_sheet`, `calibrate_east_sheet`) and stitching them (`stitch_sheets`) is required before extracting wall axes (`extract_wall_axes`).  
   - *Observation R17*: Steps 1–3 confirm this sequence produced `assembled_plan` and `wall_axes` without failure.

2. **Publication Dependency on Full Wall Processing**  
   - Publishing (`publish`) requires `walls_with_openings`, which depends on:  
     - `wall_solids` (from `extrude_walls`),  
     - `door_positions` (from `resolve_door_positions`),  
     - and `cut_openings` applied to `wall_solids`.  
   - *Observation R17*: The failed `publish` attempt (Step 4) occurred without these artifacts in the inventory, confirming their necessity.

**Untested Possibility:**  
- The trajectory did not test whether `extrude_walls` → `resolve_door_positions` → `cut_openings` could generate `walls_with_openings` from the existing `wall_axes` and `assembled_plan`. This remains a viable path for future tasks.

**Unruled-Out Cases:**  
- Alternative sequences (e.g., reordering `extract_wall_axes` and `stitch_sheets`) are not invalidated by this trajectory.  
- The role of `trace_rooms` or `build_wall_footprints` in wall generation is untested here.  

**Critical Missing Link:**  
The failure in R17 highlights that `publish` cannot be used until `walls_with_openings` is explicitly produced via the full wall-processing pipeline.
