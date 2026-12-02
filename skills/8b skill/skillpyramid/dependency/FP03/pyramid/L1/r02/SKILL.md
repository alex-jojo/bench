---
name: dependency-fp03-r02
description: |
  Build Floor Slabs After Tracing Room Boundaries
---

### Purpose
Construct floor slabs using room boundaries derived from a wall network, ensuring spatial accuracy for subsequent operations.

### When to Use
When the target deliverable requires "room floors and walls" (as in the work order for `floor-plan-FP03-training-R02`). This skill ensures `room_boundaries` are defined before creating floor slabs.

### Inputs / Expected Context
- A valid `wall_network` from `weld_endpoints`  
- Pre-existing `door_positions` from `resolve_door_positions`  
- `wall_solids` from `extrude_walls`  

### Workflow
1. [reuse skill: trace-rooms | when: wall network is formed | provides: room boundaries for floor slab construction]  
2. Execute `build_floor_slabs` to generate `floor_slabs` using `room_boundaries` from step 1.  
3. Validate `floor_slabs` presence in `available_outputs` before proceeding to `publish`.  

### Verification
Confirm `room_boundaries` and `floor_slabs` are listed in `available_outputs` after execution.  

### Constraints / Guardrails
- Requires a valid `wall_network` input; fails if walls are disconnected or incomplete.  
- Must call `trace_rooms` before `build_floor_slabs`; cannot skip this step.  
- Single-use: Cannot be reapplied to the same wall network once executed.  

### Output
`floor_slabs` - Room floor slabs defined within traced room boundaries.
