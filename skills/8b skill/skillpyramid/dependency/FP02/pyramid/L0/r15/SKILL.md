---
name: dependency-fp02-r15
description: |
  Provisional Skill: **Floor Slab Construction Dependency**
---

### Provisional Skill: **Floor Slab Construction Dependency**

**Supported Rule:**  
To deliver the required output `floor_slabs`, the tool `build_floor_slabs` must be explicitly called. This step is independent of other operations like wall extrusion or door positioning, which do not inherently produce floor slabs.

**Applicability:**  
This rule applies when the target deliverable is `floor_slabs` and the starting inventory lacks this output. The trajectory demonstrates that omitting `build_floor_slabs` results in a publication rejection, as the required artifact is absent.

**Unresolved Case:**  
The evidence does not confirm whether `build_floor_slabs` could be derived from alternative workflows (e.g., combining `wall_solids` with other tools). However, the trajectory explicitly rules out such possibilities, as no intermediate outputs in the inventory (e.g., `wall_solids`, `walls_with_openings`) are linked to floor slab generation.

**Citation:**  
Trajectory `R15` (FP02) shows that `floor_slabs` was never produced, leading to a rejected publication. The missing `build_floor_slabs` step is the sole untested possibility, while all other operations are confirmed to be irrelevant to the target output.
