---
name: dependency-fp09-r16
description: |
  Provisional Skill: Floor-Plan Completion Workflow
---

### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rules**:  
1. **Sequential Dependency**:  
   - `weld_endpoints` → `resolve_door_positions` → `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `cut_openings` → `publish`.  
   - This order ensures wall networks are resolved before door positions, rooms are traced for slab boundaries, and wall solids are extruded before openings are cut.  
   - **Applicability**: Required for the recorded conditions (e.g., `assembled_plan`, `split_axes`, `wall_axes` in starting stock).  

2. **Final Publication Condition**:  
   - `publish` is valid **only when** `walls_with_openings`, `floor_slabs`, and `room_boundaries` are present.  
   - **Evidence**: Trajectory R16’s successful publication relied on these outputs (step 8).  

**Unresolved Cases**:  
- **Alternative Paths**: Could `build_wall_footprints` be deferred? The evidence does not rule this out, but the recorded trajectory prioritizes it after `trace_rooms`.  
- **Tool Reusability**: Tools like `split_intersections` or `calibrate_mosaic` are unused here; their absence may not invalidate the workflow but could introduce variability.  

**Caveats**:  
- This sequence is provisional and derived from a single successful trajectory (R16). Other orders might succeed or fail under different starting stocks or tool availability.  
- **Irreversible Failures**: If any step fails (e.g., missing inputs), the workflow cannot resume (per public instructions).  

**Cited Observations**:  
- Trajectory R16’s step 1–8 confirms the sequential dependencies and final publication.  
- All intermediate outputs (e.g., `wall_network`, `door_positions`, `wall_solids`) are explicitly generated in the recorded order.
