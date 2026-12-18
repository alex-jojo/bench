---
name: dependency-fp07-r20
description: |
  Skill: Resolving Door Positions Requires Sequential Wall Preparation
---

### Skill: Resolving Door Positions Requires Sequential Wall Preparation  
**Supported Rules:**  
1. **Dependency Chain:** `resolve_door_positions` requires prior completion of `weld_endpoints` (to create `wall_network`), `build_wall_footprints`, and `trace_rooms` (to generate `room_boundaries`). This sequence was critical in trajectory R20 to produce `door_positions`.  
2. **Inventory Prerequisites:** The initial inventory (`assembled_plan`, `split_axes`, `wall_axes`, `east_metric`, `west_metric`) must be combined with outputs from `weld_endpoints`, `build_wall_footprints`, and `trace_rooms` to enable `resolve_door_positions`.  

**Applicability:**  
- Valid in cases where wall networks, footprints, and room boundaries are explicitly required for door placement (as in R20).  
- **Untested Possibility:** Could `resolve_door_positions` bypass `trace_rooms` if room boundaries are inferred from other data?  
- **Evidence Rules Out:** Missing `wall_network` or `room_boundaries` would prevent `resolve_door_positions` in this instance (confirmed by R20’s step 4 success).  

**Unresolved Cases:**  
- Alternative workflows might exist if `wall_network` or `room_boundaries` are derived differently.  
- The role of `assembled_plan` and `split_axes` in door positioning remains unspecified.  

**Citation:** Trajectory R20 (steps 1–4) confirms the dependency chain; no contradictions observed.
