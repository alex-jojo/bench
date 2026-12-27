---
name: dependency-fp06-r03
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Floor slabs must be explicitly built to satisfy the "complete_model" deliverable.**  

**Observations establish:**  
- The trajectory executed steps for walls (e.g., `extrude_walls`, `cut_openings`, `resolve_door_positions`) but **did not include `build_floor_slabs`**, which is required to produce `floor_slabs`.  
- The final `publish` action was **rejected**, indicating the deliverable `complete_model` was incomplete.  

**Untested possibility:**  
- The `floor_slabs` might have been implicitly included in the `assembled_plan` or `metric_mosaic` (starting stock), but the trajectory did not confirm this.  

**Evidence rules out:**  
- The `build_floor_slabs` step was **not performed**, and no intermediate output (`floor_slabs`) was generated, meaning the floor slabs were **not part of the final model**.  

**Alternative explanation:**  
- The rejection could also stem from missing wall-related outputs (e.g., `wall_solids`, `walls_with_openings`), but the trajectory completed all wall-related steps. The critical gap remains the **absence of floor slabs**, which is explicitly required by the target.  

**Applicability:**  
- This skill applies to work orders requiring both floors and walls, where `build_floor_slabs` must be explicitly called if `floor_slabs` are not pre-existing in the starting stock.
