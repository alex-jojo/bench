---
name: dependency-fp06-r15
description: |
  Provisional Skill: Floor Slab Construction Dependency
---

### Provisional Skill: Floor Slab Construction Dependency

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the `build_floor_slabs` tool must be executed **after** `extrude_walls` and `cut_openings` to ensure wall solids with openings are ready. This sequence is critical for aligning floor slab creation with structural wall preparation.

**Applicability:**  
This rule applies when the starting inventory includes `wall_footprints`, `split_axes`, and `assembled_plan` (as in `FP06`), and the target requires `floor_slabs`. The trajectory **R15** demonstrates that omitting `build_floor_slabs` leads to a publication rejection, confirming its necessity.

**Unresolved Cases:**  
- **Untested Possibility:** Could `build_floor_slabs` require additional inputs (e.g., room boundaries or calibration data) not explicitly listed in the starting stock?  
- **Evidence Rules Out:** The failure in `R15` confirms that `floor_slabs` cannot be generated without prior wall solids and openings, as these were present in the inventory at step 3.  

**Alternative Explanations:**  
- The `metric_mosaic` or `calibrate_*` tools might indirectly influence floor slab dimensions, but the trajectory does not test this.  
- The `trace_rooms` tool could define room boundaries, but its absence in `R15` does not invalidate the dependency on `build_floor_slabs` for the deliverable.  

**Citation:**  
Trajectory `R15` (step 4) rejects publication due to missing `floor_slabs`, confirming the necessity of `build_floor_slabs` after wall preparation.
