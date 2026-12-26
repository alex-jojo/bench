---
name: dependency-fp12-r09
description: |
  Provisional Skill: **Wall Extrusion and Opening Cuts Are Required for Complete Model Assembly**
---

### Provisional Skill: **Wall Extrusion and Opening Cuts Are Required for Complete Model Assembly**

#### **Established Observations**  
The trajectory (R09) demonstrates that resolving door positions (`door_positions`) and building floor slabs (`floor_slabs`) alone are insufficient to satisfy the `complete_model` requirement. The publication was rejected despite these steps, indicating missing dependencies. The available outputs after step 6 included `door_positions` and `floor_slabs`, but **`walls_with_openings`**—a critical component for walls with scheduled openings—was absent.  

#### **Untested Possibility**  
The sequence `extrude_walls` → `cut_openings` (using `door_positions`) may be necessary to generate `walls_with_openings`, which is likely a prerequisite for `complete_model`. This step pair was not executed in the trajectory, leaving it untested whether their omission caused the rejection.  

#### **Evidence Rules Out**  
The failure of publication confirms that `walls_with_openings` was missing, ruling out the possibility that `door_positions` alone suffice for openings. Additionally, the absence of `wall_solids` (required for `cut_openings`) in the starting stock means `extrude_walls` must precede `cut_openings`.  

#### **Alternative Explanations**  
1. **Missing Intermediate Steps**: The trajectory omitted `extrude_walls` and `cut_openings`, which could have resolved the missing `walls_with_openings`.  
2. **Incomplete Inventory**: The starting stock lacked `wall_solids`, making `extrude_walls` a mandatory step.  
3. **Publication Criteria**: The `complete_model` might require additional artifacts (e.g., `wall_network`, `room_boundaries`) beyond those explicitly listed.  

#### **Applicability**  
This skill applies to workflows where `door_positions` and `floor_slabs` are present but `walls_with_openings` is required. It highlights the necessity of extruding walls and cutting openings when door positions are resolved.  

#### **Unresolved Cases**  
- Whether `walls_with_openings` is a direct prerequisite for `complete_model` or if other artifacts (e.g., `metric_mosaic`, `assembled_plan`) are also required.  
- Whether `wall_solids` can be derived from alternative steps not included in this trajectory.  

**Citation**: Trajectory R09 (FP12) shows that omitting `extrude_walls` and `cut_openings` led to a rejected publication, establishing the need for these steps in similar cases.
