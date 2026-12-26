---
name: dependency-fp09-r13
description: |
  Skill: **Provisional Rule for Floor Slab Construction**
---

### Skill: **Provisional Rule for Floor Slab Construction**

**Supported Rules:**  
- **`build_floor_slabs` is required** to produce the deliverable `floor_slabs`, which is explicitly stated in the work order.  
- **`floor_slabs` must be generated** before `publish` can succeed, as evidenced by the rejection of the final submission in trajectory R13.  

**Applicability:**  
- This rule applies when the target output `floor_slabs` is required and the inventory lacks it.  
- The tool `build_floor_slabs` must be called **after** prerequisite steps that establish room boundaries or wall networks (e.g., `trace_rooms`, `weld_endpoints`, or `split_intersections`), though the exact dependencies are untested in this instance.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether `trace_rooms` (which produces `room_boundaries`) is a prerequisite for `build_floor_slabs`. The trajectory R13 did not include `trace_rooms`, but its absence does not definitively rule it out.  
- **Alternative Explanation:** The failure could stem from missing intermediate steps (e.g., `extrude_walls` or `cut_openings`) that indirectly affect slab construction, though the evidence does not confirm this.  

**Citation:**  
- Trajectory R13’s publication rejection confirms `floor_slabs` was absent.  
- The tool `build_floor_slabs` is the sole producer of `floor_slabs`, making its invocation mandatory.  

**Note:** A single instance cannot establish an "always" rule, but the evidence here rules out the possibility that `floor_slabs` could be generated without explicitly invoking `build_floor_slabs`.
