---
name: dependency-fp03-r04
description: |
  Provisional Skill: Cut Openings in Wall Solids
---

### Provisional Skill: Cut Openings in Wall Solids

**Supported Rules:**
- To deliver `walls_with_openings`, the **`cut_openings`** tool must be executed **after** generating `wall_solids` via **`extrude_walls`**.
- **`resolve_door_positions`** (producing `door_positions`) is a prerequisite for `cut_openings`, as seen in trajectory R04 (step 5).
- **`build_floor_slabs`** is not required for `walls_with_openings` (observed in R04 step 4, where it contributed no value to the final deliverable).

**Applicability:**
- This rule applies when the required output is `walls_with_openings` and the inventory includes `wall_solids` and `door_positions`.
- Trajectory R04 failed because `cut_openings` was never executed, despite `door_positions` being available.

**Unresolved Cases:**
- Whether **`extrude_walls`** (required to produce `wall_solids`) is implicitly included in the starting_stock or must be explicitly called. The starting_stock in R04 listed `wall_axes` but not `wall_solids`, suggesting **`extrude_walls`** may need to be invoked.

**Evidence:**
- Trajectory R04 (steps 1–6) confirmed that `split_intersections`, `weld_endpoints`, and `resolve_door_positions` are valid preparatory steps but **did not include `extrude_walls` or `cut_openings`**, leading to publication failure.

## Workflow
1. [reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries]
2. Execute `extrude_walls` to generate `wall_solids` from `wall_axes` (if not already in starting_stock).
3. Execute `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`.
