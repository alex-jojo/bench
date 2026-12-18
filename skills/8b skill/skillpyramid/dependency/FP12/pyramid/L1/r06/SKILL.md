---
name: dependency-fp12-r06
description: |
  Skill: Avoid Redundant Wall Footprint Construction while ensuring door position resolution
---

### Skill: Avoid Redundant Wall Footprint Construction  
**Purpose**  
Prevent unnecessary calls to `build_wall_footprints` when `wall_network` is available, while ensuring prerequisite door position resolution for subsequent wall modification workflows.

**When to Use**  
When `wall_network` exists but `wall_footprints` are not yet generated, and door positions are required for `cut_openings` or `walls_with_openings`.

**Inputs / Expected Context**  
- `wall_network` (from `weld_endpoints` or `split_intersections`)  
- `room_boundaries` (from `trace_rooms`)  
- `split_axes` (from `split_intersections`)  

**Workflow**  
1. Validate wall network completeness via `weld_endpoints` and `split_intersections`.  
2. [reuse skill: resolve-door-positions | when: wall network is ready | provides: door positions for openings]  
3. If `wall_footprints` are not available, call `build_wall_footprints` before `extrude_walls`.  
4. Ensure `door_positions` (from `resolve_door_positions`) is present before invoking `cut_openings` or `walls_with_openings`.  

**Verification**  
Confirm `door_positions` appears in `available_outputs` after `resolve_door_positions` execution, and `wall_footprints` is generated if required.  

**Constraints / Guardrails**  
- Requires valid wall network geometry; fails if inputs are incomplete.  
- Single-use tool; cannot be repeated without voiding the workflow.  
- Must explicitly reference `resolve_door_positions` before wall modification steps.  

**Output**  
`wall_footprints` (if generated) and `door_positions` for scheduled openings, ensuring compatibility with `cut_openings` and `walls_with_openings`.
