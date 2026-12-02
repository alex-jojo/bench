---
name: dependency-fp02-r15
description: |
  Skill: **Build Floor Slabs as a Required Final Step**
---

### Skill: **Build Floor Slabs as a Required Final Step**

**Supported Rules:**  
1. **Necessity of `build_floor_slabs`:** If the target deliverable requires `floor_slabs` and the inventory lacks this output after completing `extrude_walls`, `resolve_door_positions`, and `cut_openings`, then `build_floor_slabs` must be executed before submission.  
   - *Applicability:* Valid when `floor_slabs` is the required_output and is absent from `available_outputs` post-`cut_openings`.  
   - *Evidence:* Trajectory R15 failed publication because `floor_slabs` was missing, despite having `wall_solids` and `walls_with_openings`.  

2. **Order Dependency:** `build_floor_slabs` should precede `publish` to ensure the required output is in the inventory.  
   - *Applicability:* When `publish` is called but `floor_slabs` is not yet generated.  

**Unresolved Cases:**  
- **Alternative Outputs:** Could `floor_slabs` be derived indirectly (e.g., from `wall_solids` or `metric_mosaic`)? The evidence rules this out, as no tool in the trajectory produces `floor_slabs` except `build_floor_slabs`.  
- **Conditional Requirements:** Might `floor_slabs` be optional in some scenarios? The task explicitly mandates delivering "floor slab for every enclosed room," implying it is always required.  

**Caveats:**  
- A single failure (e.g., R15) does not establish an "always" rule, but it confirms `build_floor_slabs` is critical for this instance.  
- If `floor_slabs` were already present in `starting_stock`, this rule would not apply.  

**Trajectory Reference:**  
- **R15** demonstrates that omitting `build_floor_slabs` leads to publication rejection, validating the necessity of this step.
