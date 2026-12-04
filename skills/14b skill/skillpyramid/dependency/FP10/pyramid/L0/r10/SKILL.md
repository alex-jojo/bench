---
name: dependency-fp10-r10
description: |
  Provisional Skill: Floor-Plan Model Assembly Workflow
---

### Provisional Skill: Floor-Plan Model Assembly Workflow

**Observed Rule**:  
To deliver a complete floor-plan model with rooms, floors, and walls with scheduled door openings, the following sequence is effective:  
1. **Resolve door positions** (`resolve_door_positions`) to locate openings.  
2. **Trace rooms** (`trace_rooms`) to define boundaries.  
3. **Build floor slabs** (`build_floor_slabs`) and **construct wall footprints** (`build_wall_footprints`) for foundational elements.  
4. **Extrude walls** (`extrude_walls`) to create full-height solids.  
5. **Cut openings** (`cut_openings`) using prelocated door positions.  
6. **Publish** (`publish`) when all required outputs (e.g., `floor_slabs`, `walls_with_openings`) are confirmed.  

**Applicability**:  
- This sequence worked in trajectory **R10** with starting stock including `assembled_plan`, `wall_network`, and `split_axes`.  
- Assumes `resolve_door_positions` must precede `cut_openings` to ensure openings align with model coordinates.  

**Unresolved Cases**:  
- **Untested possibilities**: Could `trace_rooms` be deferred until after `extrude_walls`? Is `build_wall_footprints` redundant if `wall_network` is already present?  
- **Ruled out**: Reusing `metric_mosaic` or `assembled_plan` directly for publication was unnecessary here, as the deliverable required physical model components (`floor_slabs`, `walls_with_openings`).  

**Note**: This workflow is provisional. Alternative sequences (e.g., reordering `trace_rooms` or `build_wall_footprints`) may exist and require testing.
