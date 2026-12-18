---
name: dependency-fp07-r19
description: |
  Skill: Completing the Floor-Plan Model
---

### Skill: Completing the Floor-Plan Model  
**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) and **cut openings** (`cut_openings`) are required to generate `wall_solids` with scheduled door openings.  
2. **Build floor slabs** (`build_floor_slabs`) is necessary to fulfill the "room floors" requirement in the target deliverable.  
3. **Resolve door positions** (`resolve_door_positions`) must precede `cut_openings` to ensure openings are correctly placed in model coordinates.  

**Applicability:**  
These steps are critical for the `complete_model` deliverable, as evidenced by the rejection of the final publication in trajectory R19. The missing outputs `wall_solids`, `walls_with_openings`, and `floor_slabs` were not generated, and `door_positions` were absent from the inventory before submission.  

**Unresolved Cases:**  
- The trajectory did not use `calibrate_mosaic` or `trace_rooms`, which might be alternative paths to achieve the target, but their necessity is undetermined.  
- The order of `extrude_walls` and `build_floor_slabs` could vary without affecting the outcome, as no feedback rules out such flexibility.  

**Citations:**  
- Trajectory R19's publication rejection (step 7) confirms the absence of required artifacts (`wall_solids`, `walls_with_openings`, `floor_slabs`).  
- The starting stock lacked `east_metric` initially, but it was added via `calibrate_east_sheet` (step 1), highlighting the need for calibration steps before assembling the plan.  

**Alternative Explanations:**  
- The absence of `resolve_door_positions` might not always invalidate the model, but in this case, the lack of door positions directly correlates with the incomplete state of `walls_with_openings`.  
- The use of `build_wall_footprints` instead of `extrude_walls` suggests a potential deviation from the standard workflow, but no evidence rules out its validity in other contexts.
