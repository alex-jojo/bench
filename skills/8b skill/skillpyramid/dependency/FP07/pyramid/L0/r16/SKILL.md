---
name: dependency-fp07-r16
description: |
  Provisional Skill: Floor-Plan Completion Sequence
---

### Provisional Skill: Floor-Plan Completion Sequence

**Supported Rules:**  
1. **Trace Rooms First:** `trace_rooms` must precede `build_floor_slabs` to establish room boundaries for slab construction.  
2. **Door Position Resolution:** `resolve_door_positions` must occur before `cut_openings` to ensure openings are correctly located.  
3. **Final Publication:** `publish` requires all intermediate outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) to be present.  

**Applicability:**  
This sequence applies when starting stock includes `assembled_plan`, `wall_solids`, `wall_network`, and `split_axes`, and when the target deliverable is a complete model with door openings.  

**Unresolved Cases:**  
- **Alternative Orders:** Could `build_floor_slabs` be performed after `cut_openings`? The evidence does not rule this out, but the trajectory’s success relies on the tested sequence.  
- **Missing Dependencies:** If `wall_solids` are absent, `extrude_walls` would be required, but this case assumes starting stock includes them.  

**Evidence Rules Out:**  
- Cutting openings without resolved door positions (`door_positions`) is invalid. The trajectory’s `cut_openings` step depends on prior `resolve_door_positions`.  

**Citation:** Trajectory `R16` (FP07) demonstrates this sequence’s validity, but generalization requires further testing.
