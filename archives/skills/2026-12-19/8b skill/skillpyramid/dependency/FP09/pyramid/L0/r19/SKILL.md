---
name: dependency-fp09-r19
description: |
  Skill: Completing the Floor-Plan Model
---

### Skill: Completing the Floor-Plan Model  
**Supported Rule:** To deliver a complete model (`complete_model`), the workflow requires **extruding walls into solids** (`extrude_walls → wall_solids`), **cutting openings** (`cut_openings → walls_with_openings`), and **building floor slabs** (`build_floor_slabs → floor_slabs`) after assembling the plan and splitting axes. These steps are necessary to satisfy the target deliverable.  

**Observations:**  
- Trajectory `R19` failed at `publish` because the inventory lacked `wall_solids`, `walls_with_openings`, and `floor_slabs`.  
- The trajectory included `assembled_plan` and `split_axes` but omitted critical steps for walls and floors.  
- The `calibrate_mosaic` tool was unused, suggesting the assembled plan alone is insufficient for calibration.  

**Unresolved Cases:**  
- **Alternative Explanation:** The absence of `door_positions` (required for `cut_openings`) might imply unresolved door scheduling, but the trajectory did not attempt `resolve_door_positions`. This could be a missing step or an untested possibility.  
- **Rule Applicability:** The failure rules out skipping `extrude_walls` and `build_floor_slabs` for the target deliverable. However, the exact interplay between `split_axes`, `wall_network`, and `wall_solids` remains untested.  

**Applicability:** This skill applies when the inventory includes `assembled_plan` and `split_axes` but lacks wall solids, openings, or floors. It does not establish an "always" rule, as other workflows might differ.
