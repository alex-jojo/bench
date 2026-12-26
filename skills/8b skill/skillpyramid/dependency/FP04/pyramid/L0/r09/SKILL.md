---
name: dependency-fp04-r09
description: |
  Skill: Floor-Plan Completion Sequence
---

### Skill: Floor-Plan Completion Sequence  
**Supported Rule**: To achieve a valid `complete_model`, the following steps must be executed in sequence:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a coherent wall network.  
4. **Trace rooms** (`trace_rooms`) to identify enclosed spaces.  
5. **Build floor slabs** (`build_floor_slabs`) for base surfaces.  
6. **Resolve door positions** (`resolve_door_positions`) to locate openings.  
7. **Extrude walls** (`extrude_walls`) to create full-height wall solids.  
8. **Cut openings** (`cut_openings`) to integrate door/doorway positions.  

**Applicability**: This sequence is required when starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`, and the target deliverable is `complete_model`.  

**Unresolved Case**: The trajectory failed to include steps 7 and 8 (extrude walls, cut openings), leading to publication rejection. This rules out the possibility that steps 1–6 alone suffice for `complete_model`. However, the absence of `walls_with_openings` in the final inventory confirms that these steps are mandatory.  

**Observation**: The trajectory’s `process_score` (0.6) reflects partial progress, but the final `publish` action failed due to missing required outputs. This validates that steps 7 and 8 are critical and untested in this instance.  

**Citation**: Trajectory `R09` (FP04) demonstrates that omitting wall extrusion and opening cuts voids the deliverable, even if other steps are completed.
