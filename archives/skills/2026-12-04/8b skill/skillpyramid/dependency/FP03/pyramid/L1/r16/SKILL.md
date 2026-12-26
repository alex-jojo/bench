---
name: dependency-fp03-r16
description: |
  Provisional Skill: Wall Openings Workflow with Room Boundary Integration
---

### Provisional Skill: Wall Openings Workflow with Room Boundary Integration  
**Purpose**  
Produce `walls_with_openings` by integrating room boundary detection with wall extrusion and door positioning workflows.  

**When to Use**  
When wall solids exist and room boundaries need to be defined before door placement. Requires `assembled_plan`, `wall_network`, `split_axes`, and `room_boundaries` in starting inventory.  

**Inputs / Expected Context**  
- `wall_network` from `weld_endpoints` and `split_intersections`  
- `split_axes` for spatial alignment  
- `room_boundaries` generated via `trace-rooms`  
- `assembled_plan` for contextual validation  

**Workflow**  
1. [reuse skill: trace-rooms | when: extrude_walls | provides: room_boundaries]  
2. Execute `extrude_walls` to create wall solids from footprints  
3. Use `resolve_door_positions` to map openings to room boundaries  
4. Run `cut_openings` to produce final `walls_with_openings`  

**Verification**  
Confirm `room_boundaries` appears in `available_outputs` after step 1, and `walls_with_openings` is generated post-step 4.  

**Constraints / Guardrails**  
- Requires valid `wall_network` and `room_boundaries` inputs  
- Cannot parallelize steps 3 and 4 without explicit dependency resolution  
- Fails if `trace-rooms` output is missing or invalid  

**Output**  
`walls_with_openings` - Wall solids with door openings aligned to room boundaries
