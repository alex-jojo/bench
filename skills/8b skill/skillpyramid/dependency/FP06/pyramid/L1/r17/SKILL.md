---
name: dependency-fp06-r17
description: |
  Ensure floor slabs are built after wall preparation to satisfy publication requirements
---

### Skill: Building Floor Slabs as Final Step in Wall Preparation Workflow  
**Applicability**: When the deliverable requires walls_with_openings and floor slabs, and the inventory lacks `floor_slabs` after completing wall operations.  
**Observations**:  
- The trajectory failed to include `build_floor_slabs`, resulting in missing `floor_slabs` at publication.  
- The `publish` step was rejected due to absence of `floor_slabs` (required for `complete_model`).  
- Wall operations (`extrude_walls`, `cut_openings`) were completed, but floor slabs were not.  

**Actionable Rule**:  
Always execute `build_floor_slabs` after wall preparation steps but before finalizing the model.  

**Workflow**  
1. [reuse skill: wall-preparation-sequence | when: `assembled_plan` and `metric_mosaic` are available | provides: `walls_with_openings`, `wall_network`, `door_positions`]  
2. Confirm `floor_slabs` exists in inventory:  
   - If missing, execute `build_floor_slabs`  
   - If present, proceed to publication  
3. Execute `publish` only when `floor_slabs` are confirmed  

**Verification**  
Check for presence of `floor_slabs` and `walls_with_openings` in inventory before publication.  

**Constraints / Guardrails**  
- Must execute wall-preparation-sequence first  
- `build_floor_slabs` is single-use and cannot be repeated  
- Requires `assembled_plan` and `metric_mosaic` as prerequisites  
- Publication fails without `floor_slabs`  

**Output**  
- `floor_slabs` (guaranteed after step 2)  
- `walls_with_openings` (from wall-preparation-sequence)  
- `wall_network` (from wall-preparation-sequence)
