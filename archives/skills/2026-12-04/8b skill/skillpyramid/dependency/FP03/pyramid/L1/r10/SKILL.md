---
name: dependency-fp03-r10
description: |
  Provisional Skill: Floor Slab Construction Dependency with Room Boundary Tracing via Reuse
---

### Provisional Skill: Floor Slab Construction Dependency with Room Boundary Tracing via Reuse

**Supported Rule:**  
The creation of `floor_slabs` requires the prior completion of `wall_network` (via `weld_endpoints`) and the absence of unresolved dependencies like `door_positions`. This is inferred from the trajectory's successful steps (stitching sheets, extracting axes, splitting intersections, welding endpoints) and the failure at `resolve_door_positions`, which halted the process before attempting `build_floor_slabs`. 

**Applicability:**  
This rule applies when the inventory includes `wall_network` and no unresolved door/door-position conflicts. It assumes `floor_slabs` can be built independently of door positions, as the trajectory’s failure was due to a separate step (`resolve_door_positions`) rather than the absence of `wall_network`.

**Unresolved Cases:**  
- **Untested Possibility:** `door_positions` might be a prerequisite for `floor_slabs` (e.g., aligning openings). However, the evidence does not confirm this, as the trajectory never reached `build_floor_slabs`.  
- **Evidence Rules Out:** The failure at `resolve_door_positions` does not invalidate the dependency on `wall_network` for `floor_slabs`, as the process was terminated before attempting floor slab construction.  

**Citation:**  
Trajectory `R10` (steps 1–4: `stitch_sheets`, `extract_wall_axes`, `split_intersections`, `weld_endpoints` successfully produced `wall_network`). Step 5’s failure at `resolve_door_positions` prevented further actions, leaving `build_floor_slabs` unexecuted.

**Workflow Adjustment:**  
1. Invoke `stitch_sheets` to register drawing fragments.  
2. Execute `extract_wall_axes` to identify wall axes.  
3. Run `split_intersections` to divide axes at crossings.  
4. Perform `weld_endpoints` to form a coherent wall network.  
5. [reuse skill: trace-rooms | when: wall_network is available | provides: room_boundaries]  
6. Validate `room_boundaries` in `available_outputs` before proceeding.  
7. Attempt `build_floor_slabs` using the derived room boundaries.  

**Constraints / Guardrails:**  
- Requires a valid `wall_network` input; fails if walls are disconnected or incomplete.  
- Cannot be reapplied to the same wall network once executed.  
- Assumes `trace-rooms` is available for reuse in the current inventory.  
- `trace-rooms` must be present in the inventory to execute this skill.  
- The reuse of `trace-rooms` is mandatory for this workflow.
