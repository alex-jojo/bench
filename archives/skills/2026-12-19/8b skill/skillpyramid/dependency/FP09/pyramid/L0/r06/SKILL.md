---
name: dependency-fp09-r06
description: |
  Provisional Skill: **Floor Slabs Require Explicit Construction**
---

### Provisional Skill: **Floor Slabs Require Explicit Construction**

**Supported Rules:**  
1. **floor_slabs are a mandatory deliverable** for task completion, as the `publish` tool failed due to their absence in the inventory.  
2. **Building floor slabs** (`build_floor_slabs`) must occur **after** wall-related operations (e.g., `extract_wall_axes`, `extrude_walls`) to align with spatial dependencies.  

**Observations:**  
- Trajectory R06 failed to produce `floor_slabs`, despite completing steps like `stitch_sheets` and `extract_wall_axes`.  
- The `publish` tool rejected the deliverable because `floor_slabs` were not in the inventory, confirming their necessity.  

**Unresolved Cases:**  
- **Order of operations**: While `build_floor_slabs` is implied to be required, the exact dependencies (e.g., whether wall solids or axes must precede it) are untested.  
- **Alternative paths**: Could `floor_slabs` be derived from other outputs (e.g., `assembled_plan`)? The evidence rules this out, as `floor_slabs` is explicitly listed as the required output.  

**Caveats:**  
- A single failure (R06) does not establish an "always" rule; other trajectories might succeed without `build_floor_slabs` if conditions differ.  
- The absence of `wall_solids` or `room_boundaries` in the trajectory complicates determining if wall-related steps are prerequisites for floor slab construction.  

**Applicability:**  
This skill applies to instances where `floor_slabs` are explicitly required, and the inventory lacks them despite completing calibration and wall-processing steps.
