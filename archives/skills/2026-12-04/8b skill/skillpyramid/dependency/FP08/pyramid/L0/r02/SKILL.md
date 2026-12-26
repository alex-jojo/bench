---
name: dependency-fp08-r02
description: |
  Provisional Skill: Floor Slab Construction Workflow
---

### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rule**: To deliver `floor_slabs`, the following sequence must be executed:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural boundaries.  
2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a coherent wall network.  
4. **Build wall footprints** (`build_wall_footprints`) from the network.  
5. **Trace rooms** (`trace_rooms`) to identify enclosed spaces.  
6. **Build floor slabs** (`build_floor_slabs`) using room boundaries.  

**Observations**:  
- Trajectory `R02` confirms this sequence produces `floor_slabs` successfully, with all intermediate outputs (`wall_axes`, `split_axes`, `wall_network`, `wall_footprints`, `room_boundaries`) available in the inventory.  
- The workflow relies on starting stock including `assembled_plan` and `metric_mosaic` for alignment.  

**Untested Possibility**: Could `trace_rooms` be omitted if room boundaries are inferred from `wall_network`?  
**Evidence Rules Out**: The trajectory explicitly requires `trace_rooms` to generate `room_boundaries`, which is a prerequisite for `build_floor_slabs`.  

**Alternative Explanation**: If `room_boundaries` were already present in starting stock, `trace_rooms` might be skipped, but this is not the case here.  

**Applicability**: Valid only when starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`.
