---
name: dependency-fp04-r07
description: |
  Provisional Skill: **Trace Rooms Before Building Floor Slabs**
---

### Provisional Skill: **Trace Rooms Before Building Floor Slabs**

**Supported Rule:**  
To generate `floor_slabs`, the system must first execute `trace_rooms` to obtain `room_boundaries`. This is inferred from the failure to publish in trajectory **R07**, where `floor_slabs` were never produced despite completing wall-related operations (`wall_solids`). The absence of `room_boundaries` in the starting stock and the lack of a `trace_rooms` call indicate that room boundary data is a prerequisite for floor slab generation.

**Applicability:**  
This rule applies when the deliverable requires `floor_slabs` and the starting inventory lacks `room_boundaries`. The trajectory confirms that `trace_rooms` is a missing dependency in this case, as the system proceeded to `build_wall_footprints` and `extrude_walls` without first identifying room boundaries.

**Unresolved Cases:**  
- **Untested Possibility:** Could `floor_slabs` be generated directly from `wall_network` or `wall_solids` without `room_boundaries`? The evidence does not rule this out, but the failure in R07 suggests it is not sufficient.  
- **Evidence-Ruled-Out Possibility:** The trajectory explicitly shows that `publish` failed due to missing `floor_slabs`, confirming that `trace_rooms` (and thus `room_boundaries`) is required for this task.  

**Cited Trajectory:**  
- **R07** (Outcome: `task_success = false`). Observations: `floor_slabs` absent; `room_boundaries` never produced.  

**Alternative Explanations Preserved:**  
Other dependencies (e.g., calibration steps or sheet registration) might also influence `floor_slabs`, but the trajectory does not provide evidence to confirm or refute these.
