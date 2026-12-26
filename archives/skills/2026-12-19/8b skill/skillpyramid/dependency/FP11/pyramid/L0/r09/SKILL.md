---
name: dependency-fp11-r09
description: |
  Provisional Skill: Wall Extrusion and Opening Cuts Are Dependent Steps
---

### Provisional Skill: Wall Extrusion and Opening Cuts Are Dependent Steps

**Supported Rules:**  
1. **Extrude Walls Before Cutting Openings:** The trajectory failed to produce `walls_with_openings` (required for `complete_model`), indicating that `extrude_walls` (producing `wall_solids`) must precede `cut_openings`. This dependency is inferred from the absence of `wall_solids` in the final inventory, which are prerequisites for openings.  
2. **Inventory Completeness for Submission:** The `publish` tool failed because `complete_model` was not fully realized, likely due to missing `walls_with_openings`. This establishes that all structural components (floors, walls, openings) must be explicitly generated before submission.  

**Unresolved Cases:**  
- **Alternative Pathways:** It is untested whether `cut_openings` could operate without `wall_solids`, but the evidence rules out this possibility in this instance.  
- **Tool Order Flexibility:** The trajectory reordered steps (e.g., `trace_rooms` before `extrude_walls`), but the failure suggests that critical dependencies (like wall extrusion) cannot be omitted.  

**Observations Cited:**  
- Trajectory R09’s `publish` step failed due to missing `walls_with_openings` (step 6).  
- Starting stock lacked `wall_solids`, and no tool in the sequence generated them (e.g., `extrude_walls` was not executed).  
- Final inventory included `door_positions` and `floor_slabs` but not `wall_solids` or `walls_with_openings`, confirming the dependency gap.  

**Applicability:** This skill applies to workflows requiring structural elements (walls, floors, openings) where missing intermediate outputs (e.g., `wall_solids`) prevent final assembly. Reorderings or omissions of critical steps (like `extrude_walls`) will invalidate the model.
