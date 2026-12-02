---
name: dependency-fp01-r06
description: |
  Provisional Skill: **Trace Rooms Before Building Floor Slabs**
---

### Provisional Skill: **Trace Rooms Before Building Floor Slabs**

**Supported Rules:**
- To produce `floor_slabs`, the `trace_rooms` tool must first generate `room_boundaries` (observed in trajectory R06, where `floor_slabs` were never built despite completing `extract_wall_axes`).
- `trace_rooms` is required to infer room boundaries, which are prerequisites for `build_floor_slabs` (tool dependency implied by output requirements).

**Applicability:**
- This rule applies when the target deliverable is `floor_slabs` and `room_boundaries` are not present in the inventory. The trajectory R06 failed because `trace_rooms` was never executed, leaving `room_boundaries` missing.

**Unresolved Cases:**
- Alternative pathways to `room_boundaries` (e.g., via `split_intersections` or `weld_endpoints`) are untested in this instance. The evidence does not rule out such possibilities, though `trace_rooms` is the only explicitly listed tool producing `room_boundaries`.

**Observations:**
- Trajectory R06 attempted `publish` without `floor_slabs`, which was rejected (observation: `publication_rejected`). This confirms that `floor_slabs` are required for submission but were never generated due to missing `room_boundaries`.
