---
name: dependency-fp08-r15
description: |
  Provisional Skill: Floor Slab Construction Dependency
---

### Provisional Skill: Floor Slab Construction Dependency  
**Rule:** If `wall_solids` is present in the inventory, `build_floor_slabs` must be executed before `publish` to satisfy the required output `floor_slabs`.  

**Applicability:**  
- **Established by Observations:** In trajectory R15, `wall_solids` was generated via `extrude_walls` (Step 1), but `build_floor_slabs` was omitted. The subsequent `publish` failed (task_success: false), confirming that `floor_slabs` is a mandatory artifact for acceptance.  
- **Untested Possibility:** Could `floor_slabs` be derived indirectly (e.g., via `metric_mosaic` or `assembled_plan`)? The tools list explicitly ties `floor_slabs` to `build_floor_slabs`, ruling out alternative pathways in this context.  

**Unresolved Case:**  
- **Alternative Explanation:** If `floor_slabs` were already in `starting_stock`, this rule would not apply. However, the starting stock explicitly excludes `floor_slabs`, making this scenario invalid for the given instance.  

**Citation:** Trajectory R15 (Step 5: `publish` rejection) confirms that missing `build_floor_slabs` invalidates the deliverable.
