---
name: dependency-fp06-r10
description: |
  Sequential Processing for Complete Model Assembly with Prerequisite Validation
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Door Position Resolution → Wall Openings**: `resolve_door_positions` must precede `cut_openings` to locate openings in wall solids.  
2. **Wall Openings → Room Boundaries**: `cut_openings` (producing `walls_with_openings`) is a prerequisite for `trace_rooms` to identify rooms.  
3. **Floor Slabs Final Step**: `build_floor_slabs` is executed after room boundaries and wall openings to ensure floors align with structural elements.  
4. **Publication Dependency**: `publish` requires all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`, etc.) from prior steps.  

**Observations Establish:**  
- In trajectory **R10**, the sequence of operations successfully produced the required `complete_model` by chaining dependent outputs.  
- The inventory after each step confirmed irreversibility (e.g., `walls_with_openings` was not reprocessed).  

**Untested Possibility:**  
- Could `trace_rooms` be performed before `cut_openings` in alternate configurations? The evidence here rules this out, as `walls_with_openings` is explicitly needed for room boundaries.  

**Alternative Explanations:**  
- If starting_stock lacked `door_positions`, `resolve_door_positions` would be mandatory early. However, this instance assumes it is available.  
- The order of `split_intersections` or `extract_wall_axes` is not tested here, as they were not used in the successful trajectory.  

**Applicability:**  
This sequence applies to cases where the target deliverable requires calibrated fragments (`assembled_plan`), resolved door positions, and structural alignment.

## Workflow
[reuse skill: validate-door-prerequisites | when: resolve_door_positions is required | provides: wall_solids and assembled_plan prerequisites]  
1. Execute `cut_openings` to generate `walls_with_openings` from resolved door positions.  
2. Perform `trace_rooms` using `walls_with_openings` to identify room boundaries.  
3. Build `floor_slabs` after room boundaries and wall openings are confirmed.  
4. Finalize with `publish` once all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) are available.  

## Constraints / Guardrails
- Fails if prerequisites for `resolve_door_positions` are missing (handled by the reused skill).  
- Cannot proceed without `cut_openings`, `trace_rooms`, or `build_floor_slabs` being available.  
- Maintains irreversibility of processing steps as per inventory rules.
