---
name: dependency-fp11-r02
description: |
  Skill: **Floor Slabs Construction is Required for Complete Model**
---

### Skill: **Floor Slabs Construction is Required for Complete Model**

**Supported Rules:**  
- **Rule 1:** The `build_floor_slabs` tool must be executed before `publish` to produce the `floor_slabs` output, which is a mandatory component of the `complete_model` deliverable.  
- **Rule 2:** The sequence `weld_endpoints → trace_rooms → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is valid for generating walls with openings but does not inherently include floor slabs.  

**Applicability:**  
- **Rule 1 applies** in cases where the `complete_model` requires both `floor_slabs` and `walls_with_openings`.  
- **Rule 2 applies** when walls and door openings are prioritized, but floor slabs are omitted unless explicitly constructed.  

**Unresolved Cases:**  
- **Alternative Explanation:** If `floor_slabs` could be derived from existing outputs (e.g., `source_sheets` or `assembled_plan`), the trajectory might succeed without `build_floor_slabs`. However, the evidence (trajectory R02) explicitly rules this out, as `floor_slabs` was never generated.  

**Citations:**  
- **Trajectory R02** failed at `publish` due to missing `floor_slabs` (step 7).  
- **Observation after step 6** confirms `walls_with_openings` exists but no `floor_slabs`.  

**Conclusion:**  
The failure in R02 demonstrates that `build_floor_slabs` is a required step for the `complete_model`, even if other steps are correctly ordered. This does not establish a universal "always" rule but confirms its necessity in this instance.
