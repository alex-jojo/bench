---
name: dependency-fp08-r02
description: |
  Provisional Skill: Floor Slab Construction Workflow
---

### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Sequential Dependency:** To produce `floor_slabs`, the following steps must be completed in order:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs`.  
   - This sequence ensures wall networks, room boundaries, and footprints are resolved before slab generation.  
2. **Publication Trigger:** Once `floor_slabs` is generated, `publish` can be used to finalize the deliverable, provided all required outputs (e.g., `assembled_plan`, `metric_mosaic`) are already in the inventory.  

**Applicability:**  
- Valid for work orders requiring `floor_slabs` as the target output, given starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`.  
- Assumes the presence of pre-existing fragments (e.g., `source_sheets`) to enable calibration and assembly.  

**Unresolved Cases:**  
- **Alternative Paths:** Could `trace_rooms` or `build_wall_footprints` be omitted in other scenarios? The evidence rules out this possibility in this instance, as omitting `trace_rooms` would leave room boundaries unresolved, preventing slab construction.  
- **Parallel Operations:** Are steps like `calibrate_east_sheet` or `stitch_sheets` ever required? This trajectory does not involve them, but their absence is not explicitly ruled out for other contexts.  

**Caveats:**  
- This workflow is provisional and derived from a single successful trajectory. It does not establish universal rules (e.g., "always" require `trace_rooms`).  
- The sequence assumes no missing inputs (e.g., `wall_solids` or `door_positions`), which are not part of the required output list here.  

**Trajectory Reference:**  
- **ID:** R02 (FP08)  
- **Observations:** All steps completed without irreversible failures, with `floor_slabs` and `publish` accepted as final outputs.
