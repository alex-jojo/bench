---
name: dependency-fp08-r20
description: |
  Provisional Skill: Floor-Plan Completion Sequence
---

### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Floor Slabs and Walls Must Be Constructed First:**  
   - `build_floor_slabs` and `extrude_walls` are prerequisites for the final model. Observations in trajectory R20 confirm that `floor_slabs` and `wall_solids` are generated before resolving door positions or cutting openings.  
   - **Applicability:** Required for any instance with a "complete_model" target.  
   - **Unresolved Case:** If floor slabs or walls are missing from starting_stock, this step would fail, but the trajectory assumes these are available.  

2. **Door Openings Require Intermediate Steps:**  
   - `resolve_door_positions` must precede `cut_openings` to produce `walls_with_openings`. Trajectory R20 validates this dependency.  
   - **Applicability:** Mandatory for models with scheduled door openings.  
   - **Untested Possibility:** Could door positions be inferred without explicit resolution? The evidence rules this out here, as `door_positions` is a required input for `cut_openings`.  

3. **Final Publication Depends on All Artifacts:**  
   - `publish` requires `floor_slabs`, `wall_solids`, `walls_with_openings`, and other components (e.g., `assembled_plan`, `room_boundaries`). Trajectory R20’s successful publication confirms this.  
   - **Applicability:** General rule for deliverables requiring full model integration.  
   - **Alternative Explanation:** If `walls_with_openings` is missing, publication would fail. This aligns with the trajectory’s success.  

**Citations:**  
- Trajectory R20 (steps 1–5) demonstrates the sequence and dependencies.  
- Observations in steps 1–4 show incremental output creation.  
- The final `publish` step in step 5 confirms all required outputs are present.  

**Limitation:** This sequence is validated for FP08 but may not apply universally (e.g., if starting_stock differs).
