---
name: dependency-fp03-r18
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the successful completion of the floor-plan model requires sequential application of specific tools in a defined order: `build_floor_slabs`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`, and final `publish`. This sequence ensures that all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `door_positions`) are generated and validated before submission.  

**Observations:**  
- **Confirmed Rules:**  
  1. **Single-Use Processing:** Each tool (e.g., `extrude_walls`) is applied once, with no repeats, as confirmed by the `work_units` decrement and `candidate_voided` status.  
  2. **Dependency Chain:** Outputs from earlier steps (e.g., `wall_solids` from `extrude_walls`) are reused by subsequent tools (e.g., `cut_openings` requires `wall_solids`).  
  3. **Publication Trigger:** `publish` is only called when all required artifacts (`complete_model`) are in the confirmed inventory, as seen in the final step.  

- **Untested Possibility:**  
  Could `calibrate_mosaic` or `stitch_sheets` be used earlier to refine the assembled plan before extruding walls? The trajectory does not include these steps, but their omission does not violate rules, as the final `assembled_plan` is already in the starting stock.  

- **Ruled-Out Possibility:**  
  Reordering `resolve_door_positions` before `extrude_walls` would fail, as `door_positions` depend on `wall_solids` (from `extrude_walls`). The trajectory’s success confirms this dependency.  

**Alternative Explanations:**  
- The absence of `calibrate_east_sheet` or `calibrate_west_sheet` in the trajectory does not invalidate the outcome, as `east_metric` and `west_metric` are already in the starting stock.  
- The `split_axes` and `wall_axes` could have been used earlier to refine wall networks, but their omission does not impact the final deliverable, as `wall_network` is already present.  

**Citation:**  
Trajectory `R18` (instance `FP03`) confirms the validated sequence of steps and resource usage. The final `publish` action validates that all required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`) are present in the confirmed inventory.
