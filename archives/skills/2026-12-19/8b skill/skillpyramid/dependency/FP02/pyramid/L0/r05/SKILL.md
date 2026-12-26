---
name: dependency-fp02-r05
description: |
  Skill: Building Floor Slabs Requires Wall Network and Room Boundaries
---

### Skill: Building Floor Slabs Requires Wall Network and Room Boundaries  
**Supported Rules**:  
- **Sequence Rule**: `build_floor_slabs` requires prior execution of `weld_endpoints` (to create `wall_network`) and `trace_rooms` (to generate `room_boundaries`).  
- **Dependency Rule**: `floor_slabs` can only be produced if `wall_network` and `room_boundaries` are present in the inventory.  

**Applicability**:  
Valid when starting_stock includes `split_axes`, `wall_axes`, and `assembled_plan` (as in trajectory R05). The observed success of R05 confirms this sequence works under these conditions.  

**Unresolved Cases**:  
- **Alternative Path**: Could `room_boundaries` be derived without `weld_endpoints`? The evidence does not rule this out, but the trajectory’s success depends on the tested sequence.  
- **Missing Inputs**: If `wall_network` or `room_boundaries` are absent, `build_floor_slabs` fails, as seen in invalidated attempts (per public instructions).  

**Citation**: Trajectory R05 (steps 1–3) demonstrates the valid sequence, while the public task context enforces single-use processing.
