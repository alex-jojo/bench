---
name: dependency-fp09-r05
description: |
  Provisional Skill: Wall Model Construction Sequence
---

### Provisional Skill: Wall Model Construction Sequence  
**Supported Rules**:  
1. **Wall Construction Pipeline**: To deliver `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This chain ensures wall solids are generated, door positions are resolved, and openings are cut.  
2. **Preprocessing Dependencies**: The starting stock (`assembled_plan`, `wall_network`, `split_axes`, etc.) enables wall axis extraction and footprint construction, which are prerequisites for extrusion and opening cuts.  
3. **Final Publication**: `publish` must be called **only** after `walls_with_openings` is in the inventory, as confirmed by the terminal observation.  

**Unresolved Cases**:  
- **Alternative Sequences**: The evidence does not rule out scenarios where `resolve_door_positions` is performed before `extrude_walls`, though this trajectory validates the current order.  
- **Tool Redundancy**: Tools like `trace_rooms` or `calibrate_mosaic` are unused here; their necessity depends on variant task requirements.  

**Citations**:  
- Trajectory `R05` confirms the pipeline’s validity via successful output accumulation (`walls_with_openings` achieved in Step 4).  
- Observations in Steps 1–5 validate irreversibility of operations and correct inventory progression.  

**Applicability**: This skill applies to instances with similar starting stocks and deliverables, but may require adjustments for missing intermediate outputs (e.g., no `wall_axes` in this case).
