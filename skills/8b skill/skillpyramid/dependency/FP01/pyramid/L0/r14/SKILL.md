---
name: dependency-fp01-r14
description: |
  Provisional Skill: Sequential Processing for Wall Openings
---

### Provisional Skill: Sequential Processing for Wall Openings

**Supported Rules:**  
1. **Axis Preparation:** `extract_wall_axes` → `split_intersections` → `weld_endpoints` are prerequisites for constructing wall footprints and solids. This sequence ensures wall axes are resolved before extrusion.  
2. **Door Position Integration:** `resolve_door_positions` must precede `cut_openings` to align openings with model coordinates.  
3. **Mandatory Order:** The trajectory confirms that `assembled_plan` (from `stitch_sheets`) and `source_sheets` are foundational inputs, while `walls_with_openings` requires all prior steps (e.g., `wall_solids`, `door_positions`).  

**Applicability:**  
This sequence applies to instances where walls must be extruded, openings resolved, and calibrated fragments (e.g., `east_metric`, `west_metric`) integrated.  

**Unresolved Cases:**  
- **Alternative Order:** Could `build_wall_footprints` be performed before `extrude_walls`? The evidence does not rule this out, but the trajectory assumes `extrude_walls` is required first.  
- **Redundancy:** Is `split_intersections` always necessary? The trajectory’s success depends on it, but other workflows might bypass it if axes are already unambiguous.  

**Citation:**  
Trajectory R14 (FP01) demonstrates the sequence’s validity, but no single step establishes universal rules. The workflow assumes `assembled_plan` and calibrated sheets (`east_metric`, `west_metric`) are always available as starting stock.
