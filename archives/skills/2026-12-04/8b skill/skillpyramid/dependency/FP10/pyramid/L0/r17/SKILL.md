---
name: dependency-fp10-r17
description: |
  Provisional Skill: **Cutting Openings is Mandatory After Door Position Resolution**
---

### Provisional Skill: **Cutting Openings is Mandatory After Door Position Resolution**

#### **Supported Rules**  
1. **Rule**: To produce a valid `complete_model`, the `cut_openings` tool must be executed **after** `resolve_door_positions` to generate `walls_with_openings`.  
   - **Applicability**: This rule applies when the target deliverable requires scheduled door openings in wall solids (e.g., `complete_model`).  
   - **Evidence**: In trajectory `R17`, the `publish` step failed because `walls_with_openings` was absent. The steps prior to publication included `resolve_door_positions` (step 3) but skipped `cut_openings`, which produces `walls_with_openings`. This directly links the absence of `walls_with_openings` to the publication rejection.  

2. **Rule**: The `complete_model` requires all intermediate outputs from earlier steps (e.g., `floor_slabs`, `wall_solids`, `room_boundaries`).  
   - **Applicability**: These outputs are prerequisites for the final deliverable, as confirmed by the inventory after step 7 (before publication).  
   - **Evidence**: The inventory at step 7 included `floor_slabs`, `wall_solids`, and `room_boundaries`, but the missing `walls_with_openings` invalidated the model.  

#### **Unresolved Cases**  
- **Untested Possibility**: Could other missing outputs (e.g., `wall_axes`, `split_axes`) have contributed to the rejection?  
  - **Analysis**: The inventory at step 7 included `wall_axes` and `split_axes`, which were already present in the starting stock. These are not required for `complete_model` (as per the trajectory’s success in prior steps). Thus, the rejection is attributable to `walls_with_openings` alone.  

- **Untested Possibility**: Could the `metric_mosaic` or `assembled_plan` have been incomplete?  
  - **Analysis**: The starting stock included `assembled_plan` and `metric_mosaic`, and these were not modified in subsequent steps. Their completeness is assumed, as no tools act on them post-initialization.  

#### **Key Distinction**  
- **Ruled Out**: The publication failure was **not** due to missing foundational outputs (e.g., `floor_slabs`, `wall_solids`). These were present, and the issue was explicitly tied to the absence of `walls_with_openings`.  
- **Untested**: Whether alternative workflows (e.g., using `calibrate_east_sheet`/`calibrate_west_sheet` for alignment) could bypass `cut_openings` is unverified.  

#### **Caveats**  
- A single trajectory (R17) cannot confirm an "always" rule. For example, `cut_openings` might be optional in cases where door openings are pre-defined in `wall_solids`.  
- The skill assumes that `walls_with_openings` is a mandatory artifact for `complete_model`, but this depends on the specific deliverable requirements.  

This skill is applicable to instances where door openings are explicitly required in the final model and where `cut_openings` is not already incorporated into earlier steps.
