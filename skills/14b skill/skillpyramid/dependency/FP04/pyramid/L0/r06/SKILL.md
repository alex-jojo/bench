---
name: dependency-fp04-r06
description: |
  Provisional Skill: **Resolve Door Positions Dependency**
---

### Provisional Skill: **Resolve Door Positions Dependency**

**Observations:**  
In trajectory `R06`, the required output `door_positions` was absent from the inventory when the `publish` tool was invoked. The available outputs at submission included `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_network`, and `wall_footprints`, but **not** `door_positions`. The `resolve_door_positions` tool, which produces `door_positions`, was never executed in this trajectory.

**Supported Rule:**  
To fulfill a work order requiring `door_positions`, the `resolve_door_positions` tool must be explicitly invoked **after** wall axes and network data (e.g., `split_axes`, `wall_network`) are available. The failure to execute this step directly caused the publication rejection, as the required artifact was missing.

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `resolve_door_positions` be bypassed if `door_positions` were already present in `starting_stock`? (Not applicable here, as `door_positions` was not in the initial inventory.)  
- **Ruled Out:** The assumption that `build_wall_footprints` or `weld_endpoints` would indirectly generate `door_positions` is invalid. These tools produce structural data (`wall_footprints`, `wall_network`) but not door coordinates.

**Alternative Explanations Preserved:**  
The trajectory does not rule out the possibility that `resolve_door_positions` might depend on additional untested prerequisites (e.g., calibrated metrics or room boundaries). However, the evidence confirms that `resolve_door_positions` is a required, standalone step for this deliverable.
