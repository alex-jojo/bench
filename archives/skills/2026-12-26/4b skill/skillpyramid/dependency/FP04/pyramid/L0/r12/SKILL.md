---
name: dependency-fp04-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
**Systematic Construction of a Floor-Plan Model**  
The trajectory establishes that the work order requires sequential processing of architectural components (walls, floors, doors) using available outputs to build a complete model. The observed steps confirm that:  
- **Wall footprints** and **wall solids** are generated before resolving door positions.  
- **Floor slabs** are built after tracing room boundaries.  
- **Openings** are cut into walls after door positions are resolved.  
- **Final publication** occurs only when all required artifacts (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`) are in the inventory.  

**Rules Supported:**  
1. **Order-Dependent Processing:** Tools like `extrude_walls` and `build_floor_slabs` must precede door-related steps (`resolve_door_positions`, `cut_openings`).  
2. **Reuse of Intermediate Outputs:** Outputs like `wall_network` and `split_axes` are reused across steps.  
3. **Publication Threshold:** `publish` is triggered only when all deliverable components are confirmed in `available_outputs`.  

**Untested Possibility:**  
Could `stitch_sheets` or `calibrate_mosaic` be omitted if `assembled_plan` is already present? The evidence rules out this possibility because `assembled_plan` is in `starting_stock`, but the trajectory explicitly includes `stitch_sheets` (produces `assembled_plan`) as a step, suggesting it is required for the deliverable.  

**Alternative Explanation:**  
The success of the trajectory may depend on the specific order of steps, but no rule prohibits alternative sequences—only the observed steps are confirmed as valid.
