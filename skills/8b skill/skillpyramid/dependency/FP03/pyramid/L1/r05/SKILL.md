---
name: dependency-fp03-r05
description: |
  Skill: Wall Openings Workflow with Room Boundary Reuse
---

### Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Extrude Walls First**: To produce `walls_with_openings`, `extrude_walls` must be executed first to generate `wall_solids` (confirmed by trajectory R05, step 1).  
2. **Door Position Resolution**: `resolve_door_positions` must precede `cut_openings` to determine opening locations (trajectory R05, steps 3–4).  
3. **Room Boundary Prerequisite**: `trace_rooms` must be executed before `resolve_door_positions` to establish room boundaries for accurate door placement.  

**Applicability**:  
- Valid for workflows requiring `walls_with_openings` when `wall_solids` and door positions are prerequisites.  
- The sequence `trace_rooms → extrude_walls → resolve_door_positions → cut_openings` is critical.  

**Unresolved Cases**:  
- The inclusion of `trace_rooms` in the trajectory suggests alternative workflows may involve room boundaries, but this is not mandated by the evidence.  
- No evidence rules out the possibility that `trace_rooms` could be a prerequisite in other contexts (e.g., if room boundaries affect opening placement).  

**Citations**:  
- Trajectory R05: `extrude_walls` (step 1) → `cut_openings` (step 4) directly produces `walls_with_openings`.  
- `resolve_door_positions` (step 3) is a prerequisite for `cut_openings`.  
- `trace_rooms` (step 2) is now explicitly required for room-aware door placement.  

**Inputs / Expected Context**  
- A fully formed wall network (`wall_network`) derived from `split_intersections` and `weld_endpoints`.  
- [reuse skill: trace-rooms | when: wall_network is available | provides: room_boundaries]  
- No direct dependencies on `assembled_plan` or calibration outputs; focuses on spatial relationships within wall structures.  

**Workflow**  
1. Invoke `trace_rooms` to generate `room_boundaries` from the existing wall network.  
2. Validate output presence in `available_outputs` before proceeding.  
3. Execute `extrude_walls` to generate `wall_solids`.  
4. Run `resolve_door_positions` to determine opening locations.  
5. Apply `cut_openings` to produce `walls_with_openings`.  

**Verification**  
Confirm `room_boundaries`, `wall_solids`, and `walls_with_openings` are listed in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires a valid `wall_network` input; fails if walls are disconnected or incomplete.  
- Does not handle room boundary inference from external data (e.g., `assembled_plan`).  
- Single-use: Cannot be reapplied to the same wall network once executed.  

**Output**  
`walls_with_openings` - Wall solids with scheduled openings for final construction.
