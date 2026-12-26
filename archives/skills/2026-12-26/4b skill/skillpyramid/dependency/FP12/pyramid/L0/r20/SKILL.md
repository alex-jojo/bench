---
name: dependency-fp12-r20
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes a validated sequence of processing steps to assemble the floor-plan model:  
1. **`build_wall_footprints`** (adds `wall_footprints`)  
2. **`extrude_walls`** (adds `wall_solids`)  
3. **`resolve_door_positions`** (adds `door_positions`)  
4. **`cut_openings`** (adds `walls_with_openings`)  
5. **`publish`** (finalizes the model using `assembled_plan`, `floor_slabs`, `walls_with_openings`, and other confirmed outputs).  

**Observed Conditions:**  
- All required outputs (`complete_model`) are generated via the specified steps, with no irreversible failures.  
- Starting stock (`assembled_plan`, `metric_mosaic`, etc.) is reused without conflict.  
- The final `publish` action succeeds, confirming the model meets the target deliverable.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The sequence of steps (wall footprints → walls → door positions → openings) is validated as sufficient to complete the model.  
- **Untested:** Alternatives like calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or using `stitch_sheets` to assemble the plan were not executed, though they might logically contribute to the final output.  

**Alternative Explanations:**  
- The absence of calibration tools in the trajectory does not rule out their necessity; they could have been redundant given the starting stock includes `assembled_plan`.  
- The success of `publish` relies on the presence of `walls_with_openings` and `door_positions`, but other combinations (e.g., `wall_network` instead of `walls_with_openings`) might also suffice.  

**Rules Preserved:**  
- Processing steps are single-use and irreversible once completed.  
- The final `publish` requires all artifacts to be in the confirmed inventory.  
- Starting stock and intermediate outputs are reused to minimize calls.
