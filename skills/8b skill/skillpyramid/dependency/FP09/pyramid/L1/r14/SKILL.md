---
name: dependency-fp09-r14
description: |
  Provisional Skill: Wall Openings Preparation with Network Calibration
---

### Provisional Skill: Wall Openings Preparation with Network Calibration  
**Rule**: To produce `walls_with_openings`, first ensure the wall network is calibrated and constructed via `[reuse skill: wall-network-calibration-and-construction | when: wall_network required | provides: coherent wall structure]`, then confirm `wall_solids` and `door_positions` are available. Execute `cut_openings` after these dependencies are fulfilled.  
**Applicability**: Valid when `wall_network` (from `wall-network-calibration-and-construction`), `wall_solids` (from `extrude_walls`), and `door_positions` (from `resolve_door_positions`) exist in the inventory.  
**Observations**:  
- Trajectory R14 shows `cut_openings` (step 7) succeeds only after `wall_network` (via calibration), `wall_solids` (step 6), and `door_positions` (step 3) are confirmed.  
- The process score increments to 1.0 upon publication, confirming `walls_with_openings` meets the required output.  
**Unresolved Cases**:  
- **Untested**: Whether `wall_network`, `wall_solids`, and `door_positions` alone suffice for `cut_openings` (no prior failures contradict this).  
- **Ruled Out**: Steps like `split_intersections` or `weld_endpoints` are not directly required for `cut_openings`, as their outputs (`split_axes`, `wall_network`) are not dependencies for the final deliverable.  
**Alternative Explanations**:  
- Other steps (e.g., `trace_rooms`, `build_wall_footprints`) may contribute to structural integrity but are not critical for the `walls_with_openings` workflow.  
- The sequence could vary if intermediate outputs are reused, but the evidence supports the dependency chain outlined.  

This skill prioritizes the calibrated wall network and direct dependencies for `cut_openings`, ensuring minimal steps for the target deliverable.
