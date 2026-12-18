---
name: dependency-fp06-r03
description: |
  Skill: **Mandatory Floor Slab Construction for Complete Model**
---

### Skill: **Mandatory Floor Slab Construction for Complete Model**  
**Supported Rule**: To satisfy the deliverable "complete_model," the `build_floor_slabs` tool must be executed **after** `extrude_walls` and **before** `publish`.  
**Applicability**: This rule applies when the target includes "room floors" (as in the work order title) and the starting_stock lacks `floor_slabs`.  

**Observations**:  
- The trajectory **R03** failed at `publish` despite completing wall-related steps (e.g., `wall_solids`, `walls_with_openings`).  
- The `floor_slabs` output was **never generated**, as `build_floor_slabs` was absent from the steps.  
- The required_output `complete_model` likely depends on both walls and floors, but the missing `floor_slabs` invalidated the deliverable.  

**Untested Possibility**:  
- Could `floor_slabs` be derived from other outputs (e.g., `source_sheets`)? The evidence rules this out, as `build_floor_slabs` is the only tool producing it.  

**Alternative Explanation**:  
- If the work order had omitted "room floors" from the target, `floor_slabs` might be unnecessary. However, the title explicitly includes "room floors," making this scenario unlikely.  

**Citation**: Trajectory `R03` (step 1–8) demonstrates the necessity of `build_floor_slabs` for a valid `complete_model`.
