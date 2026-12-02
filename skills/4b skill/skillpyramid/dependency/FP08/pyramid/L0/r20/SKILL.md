---
name: dependency-fp08-r20
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
**Sequence of Actions for Complete Floor-Plan Model**  
The trajectory R20 demonstrates a successful workflow where the following steps, in order, produce the required deliverable:  
1. **`build_floor_slabs`** (produces `floor_slabs`)  
2. **`extrude_walls`** (produces `wall_solids`)  
3. **`resolve_door_positions`** (produces `door_positions`)  
4. **`cut_openings`** (produces `walls_with_openings`)  
5. **`publish`** (accepts `complete_model` as output).  

**Observations:**  
- All steps were executed without irreversible failure (`irreversible_failure: false`).  
- The final `publish` action succeeded, confirming that all required artifacts (`floor_slabs`, `walls_with_openings`, `door_positions`, etc.) were available in the inventory.  
- The inventory after step 4 included `walls_with_openings`, which is critical for the final model.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The sequence of steps (build floors → extrude walls → resolve doors → cut openings → publish) is validated as effective for this instance.  
- **Untested:** Alternative sequences (e.g., calibrating fragments before stitching sheets or using `stitch_sheets` instead of `build_floor_slabs`) are not ruled out. The trajectory does not include such steps, leaving their applicability unresolved.  

**Alternative Explanations:**  
- The success of `publish` could depend on the availability of `assembled_plan` and `metric_mosaic` from the starting stock, which were not modified in the trajectory.  
- The absence of `calibrate_east_sheet` or `calibrate_west_sheet` in the steps does not necessarily invalidate the outcome, as the `metric_mosaic` was already present in the starting stock.  

**Rules Supported:**  
- Processing steps must be ordered to ensure dependencies (e.g., `cut_openings` requires `wall_solids`).  
- `publish` is only valid when all required artifacts are confirmed in the inventory.  
- Single-use processing prevents reapplying completed operations.  

**Unresolved Cases:**  
- Whether `stitch_sheets` or `calibrate` tools are required for this specific deliverable.  
- If alternative tool orders (e.g., `trace_rooms` before `extract_wall_axes`) could achieve the same result.
