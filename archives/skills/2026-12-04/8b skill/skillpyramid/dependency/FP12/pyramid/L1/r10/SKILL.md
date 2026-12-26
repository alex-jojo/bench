---
name: dependency-fp12-r10
description: |
  Sequential Processing for Complete Model Assembly
---

### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Network Foundation:** `weld_endpoints` must precede `trace_rooms` to establish a coherent wall network for room boundary identification.  
2. **Floor and Wall Construction Order:** `build_floor_slabs` and `build_wall_footprints` must occur after `trace_rooms` to align structural elements with room boundaries.  
3. **Extrusion Dependency:** `extrude_walls` requires `wall_footprints` to generate full-height wall solids.  
4. **Door Integration:** [reuse skill: resolve-door-positions | when: wall_solids available | provides: door_positions] and `cut_openings` depend on `wall_solids` to accurately place and cut openings.  
5. **Final Publication:** `publish` is valid only when `walls_with_openings`, `floor_slabs`, and `room_boundaries` are in the inventory.  

**Applicability:**  
This sequence is valid when the starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`. The trajectory demonstrates that these steps, in order, produce the required `complete_model` without conflicts.  

**Unresolved Cases:**  
- Alternative sequences (e.g., `extrude_walls` before `build_wall_footprints`) may exist but are not tested here.  
- The role of `split_axes` and `wall_axes` in wall network accuracy remains unspecified.  
- The necessity of `metric_mosaic` for calibration is implied but not explicitly validated.  

**Evidence:**  
Trajectory `R10` (successful outcome) confirms the sequence works under the given starting conditions. No irreversible failures occurred, and all outputs were available for publication.  

**Limitation:**  
This example does not establish universal rules; other configurations or tool orders might yield valid results.
