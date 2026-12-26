---
name: dependency-fp08-r16
description: |
  Provisional Skill: Constructing a Complete Floor-Plan Model
---

### Provisional Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules**:  
1. **Extrude walls first** to generate `wall_solids` (via `extrude_walls`), which are prerequisites for subsequent operations like cutting openings.  
2. **Trace rooms** (`trace_rooms`) after walls are extruded to define `room_boundaries`, ensuring floor slabs align with spatial divisions.  
3. **Build floor slabs** (`build_floor_slabs`) after room boundaries are identified, as slabs depend on enclosed spaces.  
4. **Resolve door positions** (`resolve_door_positions`) and **cut openings** (`cut_openings`) sequentially to integrate door placements into wall solids.  
5. **Publish** only after all components (`walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) are finalized.  

**Applicability**:  
This sequence works when starting inventory includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_footprints`, and `wall_network`. It assumes wall extrusion and room tracing are necessary for downstream tasks.  

**Unresolved Cases**:  
- **Alternative paths**: The trajectory does not use `weld_endpoints` or `stitch_sheets`, but their absence does not invalidate this skill. Other sequences (e.g., calibrating sheets first) might exist but are not tested here.  
- **Dependency ambiguity**: The role of `metric_mosaic` and `assembled_plan` in wall extrusion is inferred but not explicitly confirmed.  

**Citations**:  
- Trajectory `R16` demonstrates success via this order.  
- Observations confirm outputs are added incrementally, validating step dependencies.  

**Note**: This skill is provisional and applies to the instance’s specific conditions. Other workflows may exist but are not ruled out by this evidence.
