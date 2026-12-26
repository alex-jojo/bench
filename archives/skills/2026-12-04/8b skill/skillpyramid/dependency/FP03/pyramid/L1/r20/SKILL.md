---
name: dependency-fp03-r20
description: |
  Floor Slab Construction Dependency Chain with Reused Room Boundary Detection
---

### Provisional Skill: Floor Slab Construction Dependency Chain

**Supported Rule:**  
To produce `floor_slabs`, the sequence `weld_endpoints` → `[reuse skill: trace-rooms | when: wall_network exists | provides: room_boundaries]` → `build_floor_slabs` is required. This chain ensures wall networks (`wall_network`) are first formed, enabling room boundary identification (`room_boundaries`), which is a prerequisite for floor slab generation.

**Applicability:**  
This rule applies when the starting inventory includes `wall_axes` and `split_axes` but lacks `room_boundaries` or `wall_network`. The trajectory demonstrates that `weld_endpoints` (step 1) must be executed to derive `wall_network`, which then enables the reused `trace-rooms` operation (step 2) to generate `room_boundaries`, which directly enables `build_floor_slabs` (step 3).

**Workflow**  
1. Invoke `weld_endpoints` to generate `wall_network` from `split_axes` and `wall_axes`.  
2. [reuse skill: trace-rooms | when: wall_network exists | provides: room_boundaries]  
3. Validate `room_boundaries` is listed in `available_outputs` before invoking `build_floor_slabs`.  

**Verification**  
Confirm `room_boundaries` is listed in `available_outputs` after execution of the reused `trace-rooms` operation.  

**Constraints / Guardrails**  
- Requires a valid `wall_network` input; fails if walls are disconnected or incomplete.  
- The reused `trace-rooms` skill cannot be reapplied to the same wall network once executed.  
- Does not handle room boundary inference from external data (e.g., `assembled_plan`).
