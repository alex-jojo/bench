---
name: dependency-fp05-r03
description: |
  Provisional Skill: **Build Floor Slabs as a Required Step**
---

### Provisional Skill: **Build Floor Slabs as a Required Step**
**Supported Rule:**  
The `build_floor_slabs` tool must be executed to produce the `floor_slabs` output, which is a mandatory component of the `complete_model` deliverable. This is inferred from the trajectory's failure to meet the target, despite completing all other steps (e.g., `walls_with_openings`, `wall_solids`, `door_positions`). The absence of `floor_slabs` in the final inventory (`available_outputs`) directly correlates with the publication rejection.

**Applicability:**  
This rule applies when the starting_stock does not include `floor_slabs` and the deliverable explicitly requires "room floors and walls" (as stated in the work order). It is critical to execute `build_floor_slabs` after wall-related operations (e.g., `extrude_walls`, `cut_openings`) to ensure structural completeness.

**Unresolved Cases:**  
- **Alternative Explanation:** If the starting_stock already included `floor_slabs`, this step might be redundant. However, the provided trajectory's starting_stock explicitly lists `source_sheets`, `assembled_plan`, and other elements but not `floor_slabs`.  
- **Untested Possibility:** Could `floor_slabs` be derived from an unlisted intermediate output (e.g., `wall_solids`)? The evidence does not rule this out, but the trajectory’s failure suggests `floor_slabs` must be explicitly built.  

**Citation:**  
Trajectory `R03` (FP05) shows the absence of `floor_slabs` in `available_outputs` at publication, correlating with the `publication_rejected` outcome. The sequence of steps excludes `build_floor_slabs`, establishing its necessity in this context.
