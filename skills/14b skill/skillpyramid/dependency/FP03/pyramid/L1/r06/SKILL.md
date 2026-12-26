---
name: dependency-fp03-r06
description: |
  Provisional Skill: Door Position Publication Dependency with Room Boundary Reuse
---

### Provisional Skill: Door Position Publication Dependency with Room Boundary Reuse

**Supported Rule:**  
To deliver the door-position table (target: `door_positions`), the `resolve_door_positions` operation must be executed to generate the required `door_positions` artifact. This is confirmed by the evidence in trajectory **R06**, where the attempt to `publish` failed because `door_positions` was not present in the inventory.

**Applicability:**  
- **Required Artifact:** The `door_positions` output is explicitly required for publication (as per the work order's `required_output` field).  
- **Missing Dependency:** The trajectory shows that without `resolve_door_positions` (which produces `door_positions`), the publication is rejected. This establishes that `resolve_door_positions` is a necessary predecessor to `publish`.

**Unresolved Cases:**  
- **Untested Possibility:** The trajectory does not confirm whether other operations (e.g., `cut_openings` or `trace_rooms`) could indirectly enable `door_positions` via alternative workflows. However, the tool definitions indicate `resolve_door_positions` is the only direct producer of `door_positions`.  
- **Alternative Explanations:** The failure to publish could theoretically stem from missing calibration steps (e.g., `calibrate_mosaic`), but the inventory in R06 includes `assembled_plan` and `wall_axes`, which are not directly tied to `door_positions`.

**Observations from R06:**  
- `publish` was rejected when `door_positions` was absent.  
- `resolve_door_positions` was never invoked, leaving its necessity untested in this instance.  
- The evidence rules out publishing without `door_positions` but does not confirm whether `resolve_door_positions` is the sole valid path to obtain it.  

**Actionable Insight:**  
Future tasks requiring `door_positions` must prioritize executing `resolve_door_positions` before attempting `publish`, as this step is both necessary (per the tool's output) and unconfirmed in this case.

[reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries]
