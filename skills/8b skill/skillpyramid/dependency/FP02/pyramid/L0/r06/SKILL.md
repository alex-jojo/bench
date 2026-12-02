---
name: dependency-fp02-r06
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Supported Rules:**  
1. **Dependency Chain:** To produce `walls_with_openings`, the following must be completed in sequence:  
   - `extrude_walls` (to generate `wall_solids`).  
   - `resolve_door_positions` (to determine opening locations via `door_positions`).  
   - `cut_openings` (using `wall_solids` and `door_positions`).  
   **Applicability:** Valid in this instance (trajectory R06), where these steps were executed successfully.  

2. **Prerequisite Network:**  
   - `split_intersections` and `weld_endpoints` (producing `split_axes` and `wall_network`) are required to enable `build_wall_footprints` and subsequent extrusion.  
   - `assembled_plan` and `metric_mosaic` (from starting stock) are foundational for calibration and alignment.  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` be executed before `extrude_walls`? The evidence here rules out this possibility, as `wall_solids` are explicitly required for `cut_openings`.  
- **Tool Reuse:** The trajectory reuses `assembled_plan` and `metric_mosaic` without recalibration, implying these outputs are immutable once produced.  

**Caveats:**  
- This sequence works for the target deliverable (`walls_with_openings`) in this instance but does not establish a universal rule. Other workflows might require different dependencies (e.g., calibration steps like `calibrate_east_sheet`).  
- The success of `cut_openings` hinges on prior alignment via `split_intersections` and `weld_endpoints`, which are not explicitly mandated by the target output but are inferred from the inventory.  

**Cited Trajectory:** R06 (successful publication of `walls_with_openings`).
