---
name: dependency-fp03-r08
description: |
  Provisional Skill: Floor-Plan Assembly Workflow
---

### Provisional Skill: Floor-Plan Assembly Workflow  
**Supported Rules**:  
1. **Sequential Processing**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), weld endpoints (`weld_endpoints`), trace rooms (`trace_rooms`), build floor slabs (`build_floor_slabs`), and resolve door positions (`resolve_door_positions`) are required in this order to prepare foundational elements of the model.  
2. **Missing Dependencies**: The workflow omits critical steps (`extrude_walls`, `cut_openings`) to generate `wall_solids` and `walls_with_openings`, which are necessary for the `complete_model` deliverable.  
3. **Publication Condition**: The `publish` tool requires all artifacts in the `starting_stock` plus `walls_with_openings` (derived from `wall_solids` and `door_positions`).  

**Observations**:  
- The trajectory successfully generated `wall_network`, `room_boundaries`, `floor_slabs`, and `door_positions` but lacked `wall_solids` and `walls_with_openings`.  
- The final `publish` action failed, confirming that `walls_with_openings` is a mandatory output for acceptance.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `walls_with_openings` be derived indirectly from existing outputs (e.g., `door_positions` and `wall_network`)?  
- **Evidence Rules Out**: The absence of `wall_solids` (from `extrude_walls`) and `walls_with_openings` (from `cut_openings`) directly caused the publication rejection, indicating these steps are non-optional.  

**Applicability**: This skill applies to workflows where floor slabs, room boundaries, and door positions are prioritized but wall extrusion and opening cuts are omitted, leading to incomplete deliverables.  

**Trajectory Reference**: `R08` (FP03) highlights the necessity of `extrude_walls` and `cut_openings` for successful publication.
