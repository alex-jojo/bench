---
name: dependency-fp10-r08
description: |
  Skill: Wall Footprint Construction and Its Prerequisites
---

### Skill: Wall Footprint Construction and Its Prerequisites  
**Supported Rules:**  
- **Necessity of Wall Footprints:** `build_wall_footprints` is required to generate wall footprints, which are prerequisites for extruding walls (`extrude_walls`) and subsequent opening cuts (`cut_openings`).  
- **Dependency Chain:** `weld_endpoints` (producing `wall_network`) must precede `build_wall_footprints`, as the latter relies on a coherent wall network.  
- **Failure Indication:** In this instance, `build_wall_footprints` failed irreversibly, suggesting either incomplete prerequisites (e.g., unmet geometric conditions in `wall_network`) or tool-specific constraints not observed in prior steps.  

**Observations from Trajectory R08:**  
- Steps 1–5 successfully produced `wall_network` (via `weld_endpoints`) and other intermediates (`split_axes`, `wall_axes`).  
- Step 6 attempted `build_wall_footprints` but resulted in a `candidate_void`, ending the task. This rules out the possibility that `wall_network` alone suffices for wall footprints, implying additional unmet conditions (e.g., alignment, scale, or data completeness).  

**Unresolved Cases:**  
- **Alternative Prerequisites:** Could `assembled_plan` or `metric_mosaic` (calibration outputs) be implicit prerequisites for `build_wall_footprints`? The failure here does not confirm or deny this.  
- **Tool-Specific Failures:** The irreversible failure might stem from tool-specific errors (e.g., corrupted inputs) rather than missing steps, leaving ambiguity about whether the sequence is valid in other contexts.  

**Applicability:**  
This skill applies to workflows requiring wall footprints but should be used cautiously in cases where calibration (`calibrate_mosaic`) or assembly (`stitch_sheets`) outputs may influence downstream steps. Always verify intermediate outputs like `wall_network` before invoking `build_wall_footprints`.
