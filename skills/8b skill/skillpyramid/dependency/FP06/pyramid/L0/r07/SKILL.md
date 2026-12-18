---
name: dependency-fp06-r07
description: |
  Skill: **Floor Slabs Require Explicit Construction**
---

### Skill: **Floor Slabs Require Explicit Construction**
- **Supported Rule**: The deliverable `floor_slabs` can only be achieved by directly invoking `build_floor_slabs`. No intermediate tool (e.g., wall-related operations) produces this output.  
- **Applicability**: Valid when `floor_slabs` is the target output and `build_floor_slabs` is not already in the inventory.  
- **Unresolved Case**: The trajectory failed to call `build_floor_slabs`, leading to a rejected publication. This does not rule out the possibility that `floor_slabs` could be derived from other tools in different contexts (e.g., if `metric_mosaic` or `assembled_plan` implicitly contained floor data).  
- **Evidence**: Trajectory `R07` omitted `build_floor_slabs`, and the final inventory lacked `floor_slabs`, confirming the necessity of this tool for the task.  

**Citation**: Trajectory `R07` (step 4) failed due to missing `floor_slabs`, while `build_floor_slabs` was never executed.
