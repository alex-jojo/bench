---
name: dependency-fp03-r13
description: |
  Provisional Skill: **Wall Openings Require Sequential Wall Construction and Door Positioning**
---

### Provisional Skill: **Wall Openings Require Sequential Wall Construction and Door Positioning**

**Supported Rules:**  
1. **Dependency Chain:** To produce `walls_with_openings`, the following must be completed in sequence:  
   - `extrude_walls` (to generate `wall_solids`)  
   - `resolve_door_positions` (to generate `door_positions`)  
   - `cut_openings` (to apply openings to `wall_solids`).  

2. **Publication Timing:** The `publish` tool can only be used when `walls_with_openings` is in the confirmed inventory.  

**Applicability:**  
This rule applies to tasks requiring walls with scheduled openings. The trajectory demonstrates that omitting steps beyond sheet calibration and stitching (e.g., wall extrusion, door resolution, and cutting) prevents the required output from being available for publication.  

**Unresolved Cases:**  
- **Alternative Pathways:** Could `walls_with_openings` be generated without explicitly resolving door positions (e.g., via implicit geometric rules)? The evidence does not confirm or refute this.  
- **Tool Order Flexibility:** Might `split_intersections` or `extract_wall_axes` precede `extrude_walls` in some workflows? The trajectory does not test this.  

**Citations:**  
- **Trajectory R13** (FP03) shows `publish` failed due to absence of `walls_with_openings`, confirming that steps beyond sheet calibration are required.  
- **Observations** from steps 1–3 highlight that `assembled_plan` alone is insufficient for the target deliverable.  

**Note:** This skill is provisional and applies only to the observed case. Other workflows may involve additional steps or dependencies.
