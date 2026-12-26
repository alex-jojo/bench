---
name: dependency-fp12-r18
description: |
  Provisional Skill: Wall Model Assembly with Openings
---

### Provisional Skill: Wall Model Assembly with Openings

**Supported Rule:**  
To deliver `walls_with_openings`, the required sequence is:  
1. **Build wall footprints** (`build_wall_footprints`) to establish foundational wall geometry.  
2. **Extrude walls** (`extrude_walls`) to generate full-height wall solids (`wall_solids`).  
3. **Resolve door positions** (`resolve_door_positions`) to map openings to model coordinates (`door_positions`).  
4. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` to produce `walls_with_openings`.  
5. **Publish** only after confirming `walls_with_openings` is in the inventory.  

**Applicability:**  
- This sequence succeeded in trajectory **R18** with a `task_success` outcome.  
- Pre-existing inventory (`starting_stock`) included `wall_network`, `split_axes`, and `assembled_plan`, which likely bypassed earlier steps like `stitch_sheets` or `trace_rooms`.  
- `resolve_door_positions` and `cut_openings` were critical for achieving the target output.  

**Unresolved Cases:**  
- **Untested possibility:** Could `build_wall_footprints` be omitted if `wall_network` directly feeds into `extrude_walls`? (Not confirmed here; `build_wall_footprints` was executed in R18.)  
- **Evidence rules out:** Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or mosaic registration (`stitch_sheets`, `calibrate_mosaic`) since `assembled_plan` and `metric_mosaic` were already in `starting_stock`.  

**Alternative Explanations:**  
- The `wall_network` in `starting_stock` might have implicitly included footprint data, but `build_wall_footprints` was still required in R18.  
- `extrude_walls` might depend on `wall_footprints` rather than `wall_network` (as per tool descriptions).  

**Observations from R18:**  
- Each step completed without voiding the candidate.  
- `process_score` reached 1.0 upon successful `publish` after `walls_with_openings` was confirmed.
