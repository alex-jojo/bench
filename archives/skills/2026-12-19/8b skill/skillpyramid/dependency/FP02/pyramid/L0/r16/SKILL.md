---
name: dependency-fp02-r16
description: |
  Skill: **Mandatory Floor Slab Construction Before Publication**
---

### Skill: **Mandatory Floor Slab Construction Before Publication**  
**Supported Rule**:  
- **`build_floor_slabs` must be executed prior to `publish`** to ensure `floor_slabs` are included in the inventory.  
- **Applicability**: Required when the target deliverable explicitly includes "room floors" (e.g., `complete_model`).  

**Observations from Trajectory R16**:  
- The trajectory failed at `publish` despite having `walls_with_openings`, `room_boundaries`, and other wall-related outputs.  
- **`floor_slabs` were absent** from the final inventory, as `build_floor_slabs` was never called.  
- The `required_output` (`complete_model`) depends on both floors and walls, but the absence of `floor_slabs` invalidated the deliverable.  

**Unresolved Cases**:  
- **Alternative Explanation**: Could `floor_slabs` be derived implicitly from other outputs (e.g., `wall_solids` or `metric_mosaic`)?  
  - **Evidence Rules This Out**: No tool in the context produces `floor_slabs` without explicitly calling `build_floor_slabs`.  
- **Untested Possibility**: Could the order of operations (e.g., `trace_rooms` before `build_floor_slabs`) affect success?  
  - **Evidence Does Not Rule Out**: The trajectory’s step order may not be optimal, but the failure was definitive due to missing `floor_slabs`.  

**Caveat**: A single failure does not confirm a "never" rule. If `floor_slabs` were redundant in another context, this skill might not apply. However, in this instance, the absence of `floor_slabs` directly caused rejection.
