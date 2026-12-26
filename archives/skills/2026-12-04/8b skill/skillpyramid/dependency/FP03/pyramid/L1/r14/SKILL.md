---
name: dependency-fp03-r14
description: |
  Sequential Processing for Complete Model Assembly with Room Boundary Tracing
---

### Provisional Skill: Sequential Processing for Complete Model Assembly with Room Boundary Tracing  
**Purpose**  
Ensure wall construction hierarchy, door integration, and final assembly follow a validated sequence while reusing room boundary tracing capabilities.  

**When to Use**  
When assembling a model from wall footprints, requiring sequential wall extrusion, door positioning, and final publication with verified room boundaries.  

**Inputs / Expected Context**  
- Starting_stock containing `wall_footprints` and `door_positions`.  
- A valid `wall_network` formed from `split_intersections` and `weld_endpoints`.  
- `trace-rooms` must be executed prior to floor slab or door position-dependent operations.  

**Workflow**  
1. [reuse skill: trace-rooms | when: wall network is formed from split_intersections and weld_endpoints | provides: room_boundaries]  
2. Execute `build_wall_footprints` → `extrude_walls` → `cut_openings` to generate `wall_solids` and `walls_with_openings`.  
3. Use `resolve_door_positions` to align openings with model coordinates.  
4. Confirm `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `assembled_plan` are in `available_outputs`.  
5. Invoke `publish` to finalize the model assembly.  

**Verification**  
- Confirm `room_boundaries` appears in `available_outputs` after `trace-rooms` execution.  
- Validate all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are present before submission.  

**Constraints / Guardrails**  
- Requires a complete `wall_network` input; fails if walls are disconnected or incomplete.  
- `trace-rooms` must complete successfully before proceeding to floor slab or door position operations.  
- Cannot parallelize wall construction steps due to dependency hierarchy.  

**Output**  
- `floor_slabs` for room flooring.  
- `walls_with_openings` with resolved door positions.  
- `assembled_plan` for final model publication.
