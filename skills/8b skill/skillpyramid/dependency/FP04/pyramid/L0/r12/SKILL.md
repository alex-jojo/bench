---
name: dependency-fp04-r12
description: |
  Provisional Skill: Floor-Plan Completion Sequence
---

### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rule**: To deliver a complete model, process steps must follow this order:  
1. **Build wall footprints** (`build_wall_footprints`) to establish foundational wall geometry.  
2. **Extrude walls** (`extrude_walls`) to generate full-height wall solids.  
3. **Trace rooms** (`trace_rooms`) to define room boundaries and identify enclosed spaces.  
4. **Build floor slabs** (`build_floor_slabs`) to create room floor structures.  
5. **Resolve door positions** (`resolve_door_positions`) to map scheduled openings.  
6. **Cut openings** (`cut_openings`) to modify wall solids with door/exit placements.  
7. **Publish** (`publish`) the final model once all artifacts are available.  

**Observations**:  
- The trajectory confirms that each step’s output (e.g., `wall_footprints`, `wall_solids`, `room_boundaries`, `door_positions`, `walls_with_openings`) is required for subsequent steps.  
- The sequence avoids redundant processing (e.g., `extrude_walls` depends on `wall_footprints` from Step 1).  
- The final `publish` action succeeds only after all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are in the inventory.  

**Unresolved Cases**:  
- **Alternative Order**: Could `trace_rooms` be performed before `extrude_walls`? The evidence does not test this, but the starting stock includes `wall_network` (from `weld_endpoints`), which might allow room tracing independently.  
- **Missing Inputs**: If `wall_solids` were missing, `cut_openings` would fail, but the trajectory assumes prior steps are completed.  

**Applicability**: Valid for this instance (FP04-R12) but not generalized as an absolute rule. Other trajectories may vary based on starting stock or tool availability.
