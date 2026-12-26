---
name: dependency-fp05-r18
description: |
  Provisional Skill: Floor Slab Construction Workflow
---

### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** To produce `floor_slabs`, the following steps must occur in order:  
   - `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs`.  
   - This sequence ensures wall networks are formed, footprints are created, rooms are identified, and slabs are built.  
2. **Inventory Prerequisites:** The starting stock must include `assembled_plan`, `split_axes`, `wall_axes`, `east_metric`, and `west_metric` to enable calibration and alignment of walls.  

**Observations from Trajectory R18:**  
- The trajectory successfully generates `floor_slabs` by following the above sequence, confirming the validity of the steps.  
- Intermediate outputs like `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`) are critical for subsequent processing.  

**Unresolved Cases:**  
- **Alternative Pathways:** Could `trace_rooms` be bypassed if room boundaries are inferred from `assembled_plan`? The evidence does not rule this out, but the trajectory explicitly uses `trace_rooms`.  
- **Tool Redundancy:** Is `split_intersections` or `calibrate_mosaic` required for alignment? The trajectory does not use these tools, but their absence is not contradicted by the success of the workflow.  

**Applicability:** This skill applies to instances where `assembled_plan` and metric calibrations (`east_metric`, `west_metric`) are available, and the target is to generate `floor_slabs` from wall data.  

**Caveats:** A single successful trajectory does not confirm this sequence as universally optimal. Other workflows might achieve the same result with different steps.
