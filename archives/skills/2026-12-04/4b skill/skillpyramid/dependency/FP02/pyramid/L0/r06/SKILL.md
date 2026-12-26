---
name: dependency-fp02-r06
description: |
  **Skill:**
---

**Skill:**  
The required output `walls_with_openings` is achieved by sequentially applying `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` in that order. The trajectory confirms that these steps, when executed with the starting inventory (`assembled_plan`, `metric_mosaic`, `source_sheets`, `wall_axes`), produce the final output without voiding candidates.  

**Supported Rules:**  
1. **Order Dependency:** `cut_openings` (producing `walls_with_openings`) is only valid after `resolve_door_positions` (providing door coordinates) and `extrude_walls` (generating wall solids).  
2. **Single-Use Processing:** Repeating completed tools (e.g., `split_intersections`) voids the candidate, as seen in the trajectory’s successful completion without retries.  
3. **Inventory Reuse:** Starting outputs (`assembled_plan`, `wall_axes`) are reused across steps, aligning with the rule that intermediate outputs are available for reuse.  

**Untested Possibility:**  
Could `split_intersections` or `weld_endpoints` be omitted if `wall_axes` already contain sufficient structural data? The trajectory rules out this alternative, as `walls_with_openings` requires explicit axis splitting and endpoint welding.  

**Unresolved Case:**  
The role of `metric_mosaic` in the starting inventory is unexplored. While it is used in calibration steps (e.g., `calibrate_mosaic`), its direct impact on `walls_with_openings` is not explicitly tied to the observed steps.
