---
name: dependency-fp04-r04
description: |
  Provisional Skill: Build Floor Slabs Before Final Publication
---

### Provisional Skill: Build Floor Slabs Before Final Publication

**Supported Rules:**  
- **Necessity of `floor_slabs` for `complete_model`:** The trajectory shows that even with `walls_with_openings` and other components, the `publish` action failed. This implies that `floor_slabs` (produced by `build_floor_slabs`) are required for the `complete_model` deliverable.  
- **Order Dependency:** The `build_floor_slabs` operation was not executed in trajectory R04, suggesting it must occur before `publish` to satisfy the target.  

**Applicability:**  
- If `floor_slabs` are absent from the inventory, `publish` will fail.  
- Reuse existing outputs (e.g., `wall_solids`, `walls_with_openings`) but ensure `floor_slabs` are explicitly built.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `floor_slabs` be inferred from `room_boundaries` or `wall_footprints` without explicit processing? (Not confirmed by this trajectory.)  
- **Alternative Explanation:** The failure might stem from missing calibration steps (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`), but these were not in the starting_stock and were not executed.  

**Observations from R04:**  
- `floor_slabs` were never produced, yet `publish` was attempted.  
- The `complete_model` target likely requires both `floor_slabs` and `walls_with_openings` (which were present).  

**Actionable Insight:**  
Always execute `build_floor_slabs` before `publish` if `floor_slabs` are not in the starting_stock.
