---
name: dependency-fp03-r07
description: |
  Ensure floor slabs are constructed only after spatial boundaries are defined through wall network analysis and room tracing.
---

### Skill: Floor Slab Construction Dependency  
**Purpose**  
Ensure floor slabs are constructed only after spatial boundaries are defined through wall network analysis and room tracing.  

**When to Use**  
When `wall_network` exists but `floor_slabs` are missing, and `trace_rooms` has not been executed in the current workflow. Required before `build_floor_slabs` to define room boundaries.  

**Inputs / Expected Context**  
- A complete `wall_network` derived from `split_intersections` and `weld_endpoints`.  
- No direct dependency on `assembled_plan` or calibration outputs; focuses on wall-derived spatial relationships.  

**Workflow**  
1. [reuse skill: trace-rooms | when: wall_network is available | provides: room_boundaries]  
2. Validate `room_boundaries` presence in `available_outputs` before proceeding.  
3. Execute `build_floor_slabs` to generate `floor_slabs` using defined room boundaries.  
4. Confirm `floor_slabs` is listed in `available_outputs` before finalizing.  

**Verification**  
Confirm `room_boundaries` and `floor_slabs` are both present in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires a valid `wall_network` input; fails if walls are disconnected or incomplete.  
- Cannot be reapplied to the same wall network once executed.  
- `trace_rooms` must complete successfully before `build_floor_slabs` can proceed.  

**Output**  
`floor_slabs` - Constructed floor slabs bounded by traced room boundaries.
