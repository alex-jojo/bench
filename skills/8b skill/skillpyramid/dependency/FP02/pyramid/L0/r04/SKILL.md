---
name: dependency-fp02-r04
description: |
  Provisional Skill: **Wall Extrusion and Opening Cuts are Required for Complete Model Publication**
---

### Provisional Skill: **Wall Extrusion and Opening Cuts are Required for Complete Model Publication**

**Supported Rules:**  
1. **Sequence Dependency**: After welding wall endpoints (`weld_endpoints`), resolving door positions (`resolve_door_positions`), tracing rooms (`trace_rooms`), and building floor slabs (`build_floor_slabs`), **extruding walls** (`extrude_walls`) and **cutting openings** (`cut_openings`) are mandatory to satisfy the `complete_model` requirement.  
   - *Applicability*: This rule applies when `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes` are in the inventory, and the target deliverable includes walls with scheduled door openings.  
   - *Evidence*: In trajectory R04, the `publish` step failed despite completing the listed steps, indicating missing wall solids (`wall_solids`) and unapplied door openings (`walls_with_openings`).  

2. **Publication Validation**: The `publish` tool requires **all artifacts** listed in the `required_output` (e.g., `complete_model`) to be present.  
   - *Applicability*: This rule applies universally, as the terminal outcome (`task_success: false`) in R04 confirms rejection due to incomplete artifacts.  

**Unresolved Cases:**  
- **Alternative Explanation**: The failure in R04 might stem from missing intermediate steps (e.g., `build_wall_footprints` or `stitch_sheets`) rather than just `extrude_walls` and `cut_openings`. However, the trajectory does not include these steps, so their absence cannot be ruled out.  
- **Untested Possibility**: If `wall_solids` and `walls_with_openings` are already present, could `publish` succeed without explicitly calling `extrude_walls` or `cut_openings`? The evidence does not confirm this, as R04’s failure suggests these steps were unexecuted.  

**Caveat**: This skill is derived from a single trajectory and does not establish an "always" rule. Additional evidence is needed to confirm whether `extrude_walls` and `cut_openings` are universally required or context-dependent.
