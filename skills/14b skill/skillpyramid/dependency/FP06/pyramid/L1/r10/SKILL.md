---
name: dependency-fp06-r10
description: |
  Provisional Skill: Floor-Plan Model Completion Workflow
---

### Provisional Skill: Floor-Plan Model Completion Workflow

**Supported Rule:**  
To deliver a complete floor-plan model with rooms, floors, and door openings, perform the following sequence:  
1. [reuse skill: wall-axis-network-construction | when: need wall network | provides: wall_network]  
2. **Resolve door positions** (`resolve_door_positions`) to locate openings in model coordinates.  
3. **Cut openings** (`cut_openings`) in wall solids to create `walls_with_openings`.  
4. **Trace rooms** (`trace_rooms`) to define `room_boundaries`.  
5. **Build floor slabs** (`build_floor_slabs`) to generate `floor_slabs`.  
6. **Publish** (`publish`) when all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed in inventory.  

**Observations from Trajectory R10:**  
- The initial inventory included `wall_solids`, `wall_network`, and `assembled_plan`, but `door_positions` and `room_boundaries` were missing.  
- Steps 1–4 filled these gaps, enabling submission.  
- The process score increased incrementally with each required operation, confirming their necessity for acceptance.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Alternative sequences (e.g., `trace_rooms` before `cut_openings`) or reuse of pre-existing `wall_footprints` for floor slabs.  
- **Ruled Out:** Repeating operations (e.g., re-running `extrude_walls`) or submitting without `walls_with_openings`/`room_boundaries` (as these would void the candidate).  

**Limitations:**  
This trajectory does not confirm whether `trace_rooms` depends on `wall_network` or if `build_floor_slabs` could be deferred. Future tasks should validate these dependencies.  

**Cited Trajectory:** R10 (successful outcome with `task_success: true`).
