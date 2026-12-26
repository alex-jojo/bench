---
name: dependency-fp11-r18
description: |
  Skill: Sequential Processing for Complete Model Assembly
---

### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Floor Slabs → Wall Footprints → Wall Solids:** Building floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`) must precede extruding walls (`extrude_walls`) to generate wall solids. This ensures foundational elements are in place before creating full-height walls.  
2. **Door Position Resolution → Openings Cut:** Resolving door positions (`resolve_door_positions`) is a prerequisite for cutting openings (`cut_openings`), as door placements must be determined before modifying wall solids.  
3. **Final Publication:** The `publish` tool requires all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) to be present in the inventory.  

**Applicability:**  
These rules apply when the target deliverable is a complete model requiring floors, walls with openings, and calibrated assemblies. The sequence ensures dependencies are met (e.g., wall solids must exist before openings are cut).  

**Unresolved Cases:**  
- **Alternative Pathways:** Could wall footprints or axis splitting (`split_intersections`) be optional in other contexts? The evidence here does not rule this out, as the trajectory skips these steps.  
- **Calibration Role:** The starting stock includes `east_metric` and `west_metric`, but their use in this trajectory is untested. They may or may not be required for other workflows.  

**Trajectory ID:** R18 (FP11) confirms the validity of the sequence: `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  

**Note:** This sequence is provisional and applies only to the observed conditions. Other instances may require variations (e.g., calibrating fragments or splitting axes).
