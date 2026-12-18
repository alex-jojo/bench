---
name: dependency-fp02-r08
description: |
  Provisional Skill: **Build Floor Slabs After Extruding Walls**
---

### Provisional Skill: **Build Floor Slabs After Extruding Walls**

#### **Supported Rules**
1. **Mandatory Step**: `build_floor_slabs` must be executed **after** `extrude_walls` and **before** `publish` to ensure the complete model includes both walls and floors.  
   - **Applicability**: Required when the target deliverable (`complete_model`) explicitly includes "room floors and walls" with scheduled openings.  
   - **Observation**: Trajectory `R08` failed publication due to missing `floor_slabs` in the inventory. The `publish` step was attempted without this output, indicating a dependency gap.  

2. **Order Dependency**: The sequence `extrude_walls → build_floor_slabs → cut_openings → publish` is critical.  
   - **Evidence**: The trajectory successfully generated `wall_solids` (via `extrude_walls`) and `walls_with_openings` (via `cut_openings`), but the absence of `floor_slabs` invalidated the final output.  

#### **Unresolved Cases**
- **Alternative Explanation**: Could `floor_slabs` be derived from existing outputs like `source_sheets` or `metric_mosaic`?  
  - **Rule Out**: The trajectory’s starting stock includes `source_sheets` and `metric_mosaic`, but these are fragments, not structural components. The `build_floor_slabs` tool explicitly produces `floor_slabs`, which are required for the `complete_model`.  
- **Untested Possibility**: Might `build_floor_slabs` be redundant if the model is 2D?  
  - **Rule Out**: The target deliverable explicitly mentions "room floors and walls," implying 3D structural elements.  

#### **Caveats**
- A single trajectory cannot confirm an "always" rule, but this case establishes that `build_floor_slabs` is **necessary** when `complete_model` includes floors.  
- The skill assumes the starting stock does not include `floor_slabs`, which aligns with the trajectory’s initial inventory.  

#### **Citation**
- **Trajectory**: `R08` (failed publication due to missing `floor_slabs`).  
- **Observation**: Step 8 (`publish`) was executed without `floor_slabs`, confirming its critical role.
