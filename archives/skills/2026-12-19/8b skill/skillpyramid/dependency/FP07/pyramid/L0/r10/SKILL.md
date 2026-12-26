---
name: dependency-fp07-r10
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Extrude walls first** to generate `wall_solids` (required for subsequent operations like `cut_openings`).  
2. **Trace rooms** after extruding walls to define `room_boundaries` (ensures rooms are identified based on solid wall structures).  
3. **Build floor slabs** after tracing rooms to align `floor_slabs` with room boundaries.  
4. **Resolve door positions** before cutting openings to determine precise locations for `walls_with_openings`.  
5. **Cut openings** using resolved door positions and wall solids to create final wall structures.  
6. **Publish** only after all components (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are available.  

**Applicability:**  
This sequence is valid for cases where the starting stock includes `assembled_plan`, `wall_network`, and fragmented metrics (`east_metric`, `west_metric`). It assumes the need to extrude walls before modifying them (e.g., cutting openings) and that room tracing depends on solid wall geometry.  

**Unresolved Cases:**  
- **Alternative order:** Could `trace_rooms` be performed before `extrude_walls`? The evidence does not test this, so it remains unverified.  
- **Dependency gaps:** If `wall_solids` were missing, `cut_openings` would fail, but this case confirms the sequence works.  

**Cited Observations:**  
- Trajectory R10 successfully completes the task without irreversible failures, confirming the validity of the sequence.  
- All intermediate outputs (e.g., `wall_solids`, `room_boundaries`, `walls_with_openings`) are produced in the correct order.  

**Note:** This skill is context-specific to the given instance and does not generalize to all possible workflows.
