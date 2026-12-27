---
name: dependency-fp06-r18
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The required output **walls_with_openings** is achieved by first building wall footprints (`build_wall_footprints`), then extruding walls into solids (`extrude_walls`), and finally cutting scheduled openings (`cut_openings`). This sequence ensures the necessary intermediate outputs (e.g., `wall_solids`, `wall_footprints`) are available to enable the final operation.  

**Observed Rules:**  
- **Dependency Chain:** `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to produce `walls_with_openings`.  
- **Single-Use Processing:** Repeating steps (e.g., re-extruding walls) or missing inputs (e.g., unprocessed `wall_solids`) voids the candidate.  
- **Publication Trigger:** `publish` is valid only when all required artifacts (including `walls_with_openings`) are confirmed in `available_outputs`.  

**Untested Possibility:**  
Could `cut_openings` be applied directly to `wall_axes` instead of `wall_solids`? The trajectory assumes `wall_solids` as input, but the evidence does not rule out alternative inputs (e.g., `wall_axes` or `split_axes`).  

**Ruled-Out Possibility:**  
Using `stitch_sheets` or `calibrate_mosaic` before `cut_openings` would not align with the target output, as these tools address assembly/alignment, not opening cuts. The trajectory’s success hinges on the sequence of wall construction and modification, not calibration or sheet registration.  

**Unresolved Case:**  
Whether `resolve_door_positions` (which produces `door_positions`) is strictly required for `cut_openings` remains untested. The trajectory uses `door_positions` but does not confirm its necessity for the final output.
