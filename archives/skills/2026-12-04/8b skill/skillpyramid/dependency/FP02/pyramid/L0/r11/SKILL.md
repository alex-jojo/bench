---
name: dependency-fp02-r11
description: |
  Provisional Skill: Floor Slab Construction Sequence
---

### Provisional Skill: Floor Slab Construction Sequence  
**Supported Rule:** To deliver floor slabs for enclosed rooms, the following steps must be executed in sequence:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural boundaries.  
2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a continuous wall network.  
4. **Trace rooms** (`trace_rooms`) to identify enclosed room boundaries.  
5. **Build floor slabs** (`build_floor_slabs`) using traced room boundaries.  

**Applicability:** This sequence is valid when starting with `assembled_plan` and `metric_mosaic` (as in the instance). The trajectory confirms that these steps produce `floor_slabs` without requiring additional tools.  

**Unresolved Cases:**  
- Alternative paths (e.g., bypassing `trace_rooms` via direct slab extrusion) are not tested here.  
- The role of `source_sheets` or `calibrate_*` tools in this workflow remains unexplored.  

**Observations:**  
- Trajectory `R11` successfully completes all steps without irreversible failures.  
- The final `publish` action validates `floor_slabs` as the required output.  
- No evidence rules out dependencies on earlier steps (e.g., wall footprints or door positions).  

**Caveat:** This sequence is provisional and specific to the instance’s starting stock. Generalization requires further testing.
