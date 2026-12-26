---
name: dependency-fp12-r19
description: |
  Skill: Floor-Plan Completion Sequence
---

### Skill: Floor-Plan Completion Sequence  
**Supported Rules**:  
1. **Extrude walls before cutting openings**: `extrude_walls` produces `wall_solids`, which is a prerequisite for `cut_openings` to generate `walls_with_openings`.  
2. **Resolve door positions before cutting openings**: `resolve_door_positions` (producing `door_positions`) is required to locate openings, ensuring `cut_openings` operates correctly.  
3. **Publication dependency**: `publish` requires all intermediate outputs (`assembled_plan`, `floor_slabs`, `walls_with_openings`, etc.) from the starting stock and processed steps.  

**Applicability**:  
This sequence applies when the starting inventory includes `assembled_plan`, `floor_slabs`, `wall_footprints`, `wall_network`, and `metric_mosaic`. It assumes the target deliverable (`complete_model`) necessitates walls with openings, resolved door positions, and validated floor slabs.  

**Unresolved Cases**:  
- **Alternative paths**: If `walls_with_openings` could be generated without `resolve_door_positions` (e.g., via direct geometric rules), this trajectory’s steps would be invalid. However, the evidence here rules out such a possibility, as `door_positions` is explicitly required.  
- **Missing dependencies**: If `wall_solids` were absent from the starting stock, `extrude_walls` would be mandatory, but this case already includes `wall_footprints` and `wall_network` as starting assets.  

**Citation**: Trajectory `R19` (FP12) demonstrates successful execution of this sequence, with `publish` accepting the deliverable after all steps. The process score (1.0) confirms no missing required operations.
