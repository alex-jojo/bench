---
name: dependency-fp05-r05
description: |
  Skill: Resolving Door Positions Requires Prior Wall and Opening Processing
---

### Skill: Resolving Door Positions Requires Prior Wall and Opening Processing  
**Supported Rules:**  
1. **Dependency Chain:** To generate `door_positions`, the `resolve_door_positions` tool must be applied after creating wall solids (`wall_solids`) and cutting openings (`walls_with_openings`). This is inferred from the absence of `door_positions` in the trajectory despite completing steps like `stitch_sheets` and `split_intersections`.  
2. **Inventory Limitation:** The trajectory failed to produce `door_positions` because the required inputs for `resolve_door_positions` (e.g., `walls_with_openings`) were not generated. The existing steps only produced `assembled_plan`, `split_axes`, and `wall_axes`, which are insufficient for locating door positions.  

**Unresolved Cases:**  
- **Alternative Path:** It is untested whether `resolve_door_positions` could be applied directly to `wall_axes` or `split_axes` without prior wall extrusion or opening cuts. The evidence does not confirm or refute this.  
- **Tool Order Ambiguity:** The sequence of `extrude_walls` → `cut_openings` → `resolve_door_positions` is implied but not explicitly validated in this instance.  

**Observations:**  
- **Trajectory R05** failed to include `resolve_door_positions`, resulting in a `publication_rejected` outcome.  
- **Starting Stock** lacked `wall_solids` or `walls_with_openings`, which are prerequisites for door position resolution.  

**Applicability:** This rule applies to instances where `door_positions` is required as a deliverable, and the workflow must include wall extrusion and opening processing before resolving door positions.
