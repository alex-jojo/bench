---
name: dependency-fp01-r06
description: |
  Provisional Skill: **Floor Slab Construction Dependency**
---

### Provisional Skill: **Floor Slab Construction Dependency**

**Supported Rule:**  
To fulfill the deliverable "floor_slabs," the tool `build_floor_slabs` must be executed **after** obtaining valid room boundaries or wall networks. This step is critical and cannot be omitted, as evidenced by the rejection of the final publication in trajectory R06.

**Applicability:**  
This rule applies when the target output `floor_slabs` is required, and the inventory lacks this artifact. The trajectory demonstrates that prior steps (e.g., calibrating sheets, stitching, extracting axes) do not inherently produce `floor_slabs`, necessitating explicit use of `build_floor_slabs`.

**Unresolved Cases:**  
- **Alternative Path:** Could `floor_slabs` be derived indirectly (e.g., via `wall_solids` or `room_boundaries`)? The evidence rules this out, as no tool in the workflow produces `floor_slabs` without explicitly invoking `build_floor_slabs`.  
- **Missing Precondition:** The trajectory does not include `trace_rooms` or `weld_endpoints`, which might generate prerequisites for `build_floor_slabs`. However, the failure in R06 is attributed to the absence of `floor_slabs`, not missing inputs, implying these steps may be optional or redundant in this context.  

**Citation:**  
Trajectory R06's publication rejection (step 4) confirms that `floor_slabs` was absent from the inventory, despite completing steps involving `stitch_sheets`, `extract_wall_axes`, and `calibrate_west_sheet`. This establishes that `build_floor_slabs` is a mandatory step not executed in this instance.
