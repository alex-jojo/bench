---
name: dependency-fp05-r08
description: |
  Skill: Extrude Walls to Generate Wall Solids
---

### Skill: Extrude Walls to Generate Wall Solids  
**Supported Rules**:  
- **Extrude walls** (`extrude_walls`) must be executed **after** building wall footprints (`build_wall_footprints`) to produce `wall_solids`, a required component for the `complete_model`.  
- **Publish** can only succeed if `wall_solids` is present in the inventory, as evidenced by the rejection of the final submission in trajectory R08.  

**Applicability**:  
- This rule applies when the target deliverable (`complete_model`) requires full-height wall solids, and `wall_solids` is not already in the starting stock.  
- It is necessary when `build_wall_footprints` has been executed but `extrude_walls` has not, leaving the wall structure incomplete.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `wall_solids` be derived from another tool (e.g., `cut_openings` or `resolve_door_positions`)? The evidence rules this out, as those tools produce unrelated outputs (`walls_with_openings`, `door_positions`).  
- **Alternative Explanation**: The failure might stem from missing intermediate steps (e.g., `stitch_sheets` or `calibrate_mosaic`), but the trajectory’s inventory includes `assembled_plan` and calibration outputs, suggesting these were already fulfilled.  

**Citation**:  
- Trajectory R08’s failed publication confirms `wall_solids` was absent, despite `build_wall_footprints` being completed. This establishes the necessity of `extrude_walls` for the final deliverable.
