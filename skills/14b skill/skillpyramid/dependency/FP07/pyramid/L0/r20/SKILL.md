---
name: dependency-fp07-r20
description: |
  Provisional Skill: Door Position Resolution Workflow
---

### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To generate `door_positions` for a floor plan, the sequence **weld_endpoints → build_wall_footprints → trace_rooms → resolve_door_positions** is required when starting with `assembled_plan`, `split_axes`, and `wall_axes` in inventory. This sequence establishes wall connectivity, room boundaries, and opening coordinates necessary for resolving door positions.

**Applicability:**  
- **Confirmed** in trajectory R20:  
  - `weld_endpoints` (producing `wall_network`) was required to connect wall segments.  
  - `build_wall_footprints` (producing `wall_footprints`) followed to define wall bases.  
  - `trace_rooms` (producing `room_boundaries`) identified enclosed spaces.  
  - `resolve_door_positions` (producing `door_positions`) finalized the deliverable.  

**Unresolved Cases:**  
- **Untested possibilities:** Whether alternative sequences (e.g., `extrude_walls` or `cut_openings`) could bypass intermediate steps.  
- **Evidence rules out:** Reusing `split_axes` directly without `weld_endpoints` (as `wall_network` is explicitly required for room tracing).  

**Alternative Explanations:**  
- The need for `wall_network` might stem from dependencies in `trace_rooms`, but this trajectory does not test scenarios where `wall_network` is pre-existing.  
- The role of `room_boundaries` in `resolve_door_positions` is inferred but not explicitly documented in tool descriptions.  

**Cited Trajectory:** R20 (steps 1–5).
