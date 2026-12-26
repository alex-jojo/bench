---
name: dependency-fp02-r10
description: |
  Provisional Skill: Wall Openings Require Extrusion and Calibration
---

### Provisional Skill: Wall Openings Require Extrusion and Calibration

**Supported Rules:**  
1. **Extrusion Precedes Openings:** To produce `walls_with_openings`, the intermediate output `wall_solids` must first be generated via `extrude_walls`.  
2. **Calibration Dependency:** The `calibrate_mosaic` tool (used in the trajectory) is not directly required for `walls_with_openings` but is part of a parallel path for plan alignment.  
3. **Publication Requirements:** The deliverable `walls_with_openings` must be explicitly generated; missing steps (e.g., `cut_openings`) result in publication rejection.  

**Applicability:**  
This skill applies to work orders requiring `walls_with_openings` as the final output. The trajectory **R10** demonstrates that omitting `extrude_walls` and `cut_openings` leads to failure, while the presence of `wall_solids` is critical for subsequent opening operations.  

**Unresolved Cases:**  
- **Alternative Path:** Could `cut_openings` be applied to non-solid wall representations (e.g., `wall_footprints`)? The evidence rules this out, as `wall_solids` is explicitly required.  
- **Parallel Operations:** The trajectory’s use of `calibrate_mosaic` and `stitch_sheets` may coexist with `extrude_walls` but does not replace the necessity of extrusion for openings.  

**Citations:**  
- Trajectory **R10** shows publication rejection due to absence of `walls_with_openings`, confirming the necessity of `cut_openings`.  
- The absence of `wall_solids` in available outputs (step 5) validates that `extrude_walls` must precede `cut_openings`.  

**Note:** This skill does not establish an "always" rule, as other workflows might involve different dependencies.
