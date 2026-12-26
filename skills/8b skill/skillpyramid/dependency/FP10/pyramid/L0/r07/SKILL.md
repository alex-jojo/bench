---
name: dependency-fp10-r07
description: |
  Provisional Skill: **Door Position Resolution Dependency**
---

### Provisional Skill: **Door Position Resolution Dependency**

**Supported Rule:**  
To fulfill a work order requiring `door_positions`, the `resolve_door_positions` tool must be executed **before** `publish`. This step is critical for generating the required output, as no other tool in the inventory produces `door_positions`.

**Applicability:**  
This rule applies to work orders where the target deliverable explicitly requires `door_positions` (e.g., "Deliver the scheduled door positions in model coordinates"). It is valid when the starting inventory does not include `door_positions` and the required tools are available.

**Observations from Trajectory R07 (FP10):**  
- The trajectory failed to include `resolve_door_positions`, despite having `assembled_plan`, `metric_mosaic`, and `wall_axes` in the starting inventory.  
- The `publish` step was executed prematurely, leading to a **publication_rejected** outcome.  
- The `trace_rooms` and `build_floor_slabs` steps, while valid, do not contribute to the required `door_positions` output.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `split_intersections` or `weld_endpoints` indirectly enable door position resolution?  
- **Evidence Rules Out:** No tool in the trajectory (e.g., `stitch_sheets`, `extrude_walls`, `calibrate_mosaic`) produces `door_positions`. The only tool capable of this is `resolve_door_positions`, which was omitted.  

**Conclusion:**  
The failure in R07 demonstrates that omitting `resolve_door_positions` invalidates the deliverable. Future tasks must ensure this step is included when `door_positions` is required.
