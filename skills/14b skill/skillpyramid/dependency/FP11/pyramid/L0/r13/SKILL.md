---
name: dependency-fp11-r13
description: |
  Provisional Skill: Room Floor Slab Generation Workflow
---

### Provisional Skill: Room Floor Slab Generation Workflow

**Supported Rule**:  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the sequence **`weld_endpoints → trace_rooms → build_floor_slabs`** is required when starting with `assembled_plan`, `split_axes`, and `wall_axes` (as in trajectory **R13**). This sequence produces `wall_network` (via `weld_endpoints`), identifies `room_boundaries` (via `trace_rooms`), and finally generates `floor_slabs`.

**Applicability**:  
- **Required Inputs**: `assembled_plan`, `split_axes`, `wall_axes` (from starting_stock).  
- **Critical Dependencies**:  
  - `weld_endpoints` must precede `trace_rooms` to form `wall_network` (needed for room boundary detection).  
  - `trace_rooms` must precede `build_floor_slabs` to provide `room_boundaries`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `floor_slabs` be generated directly from `room_boundaries` without `weld_endpoints`? (Not ruled out by this trajectory.)  
- **Evidence-Ruled-Out**: Skipping `weld_endpoints` or `trace_rooms` would leave `room_boundaries` ungenerated, making `floor_slabs` impossible (as observed in R13’s successful path).  

**Alternative Explanations**:  
- If `wall_network` were pre-existing in starting_stock, `weld_endpoints` could be skipped.  
- Other tools (e.g., `build_wall_footprints`) might theoretically generate room boundaries, but this trajectory confirms the `weld_endpoints → trace_rooms` pathway.  

**Trajectory Reference**:  
- **R13** confirms the workflow succeeds with `process_score = 1.0` and `task_success = true`.
