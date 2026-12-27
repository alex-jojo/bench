---
name: dependency-fp04-r16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of processing operations—`build_floor_slabs`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`, and `publish`—is required to generate the `complete_model` deliverable. The trajectory confirms that each step depends on prior outputs (e.g., `wall_solids` enables `cut_openings`), and the final `publish` action succeeds only when all required artifacts (`floor_slabs`, `walls_with_openings`, `door_positions`, etc.) are in the inventory.  

**Observations Establish:**  
- **Confirmed Dependencies:** `extrude_walls` (requires `wall_network`), `resolve_door_positions` (requires `wall_solids`), and `cut_openings` (requires `walls_with_openings`) are executed in order.  
- **Final Acceptance:** The `publish` tool is used only after all artifacts for `complete_model` are confirmed, as evidenced by the `task_success`:true outcome.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `split_intersections` or `stitch_sheets` be skipped if `assembled_plan` is already present? The trajectory does not test this, as `assembled_plan` is in the starting stock.  
- **Ruled-Out:** Missing `resolve_door_positions` would prevent `cut_openings` from producing `walls_with_openings`, which is critical for the final deliverable.  

**Alternative Explanations:**  
- The `metric_mosaic` and `assembled_plan` in the starting stock may have been pre-calibrated, avoiding the need for `calibrate_east_sheet` or `calibrate_west_sheet`.  
- The `wall_network` could have been derived from `split_axes` instead of `wall_axes`, but the trajectory uses `wall_axes` directly.  

**Key Rule:**  
The deliverable requires a fixed sequence of operations to generate all required outputs, with no overlap or substitution allowed without explicit evidence.
