---
name: dependency-fp11-r09
description: |
  Skill: **Wall Extrusion and Opening Cut Required for Complete Model**
---

### Skill: **Wall Extrusion and Opening Cut Required for Complete Model**  
**Applicability**: When the target deliverable requires walls with scheduled door openings, the sequence must include `extrude_walls` followed by `cut_openings` after resolving door positions.  

**Observations**:  
- The trajectory failed at `publish` because `walls_with_openings` was missing from the inventory.  
- `resolve_door_positions` was executed, producing `door_positions`, but `cut_openings` was never called.  
- `extrude_walls` (required to generate `wall_solids`) was also omitted, leaving no wall solids to modify.  

**Untested Possibility**:  
- The workflow might require `extrude_walls` and `cut_openings` to create walls_with_openings, which are prerequisites for the `complete_model`.  

**Evidence Rules Out**:  
- The absence of `walls_with_openings` in the final inventory directly invalidates the possibility of completing the model without these steps.  

**Alternative Explanations**:  
- If `wall_solids` were already present in starting_stock, `extrude_walls` might be redundant. However, the starting_stock explicitly lists `wall_axes` and `assembled_plan`, not `wall_solids`, making extrusion necessary.  

**Trajectory Reference**:  
- **R09** (FP11): Missing `extrude_walls` and `cut_openings` steps caused the publication rejection.
