---
name: dependency-fp10-r18
description: |
  Provisional Skill: Wall Opening Fabrication Workflow with Reused Wall Preparation
---

### Provisional Skill: Wall Opening Fabrication Workflow with Reused Wall Preparation

**Supported Rule:**  
To deliver walls with scheduled openings, **build_wall_footprints** → **extrude_walls** → **[reuse skill: wall-network-and-door-position-preparation | when: wall_network and door_positions needed | provides: wall_network and door_positions]** → **cut_openings** is a valid sequence. This path was confirmed in trajectory **R18**, where the required output `walls_with_openings` was achieved after these steps, enabling successful publication.

**Applicability:**  
- **Starting Stock Requirements:** If `wall_network`, `wall_axes`, and `assembled_plan` are pre-existing (as in R18), **build_wall_footprints** can be executed directly without prior calibration or room tracing.  
- **Dependency Order:** `extrude_walls` must precede `cut_openings` (as in R18), since door coordinates require solid wall geometry.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `calibrate_east_sheet`/`calibrate_west_sheet` be skipped if `metric_mosaic` is already in starting_stock? The evidence does not rule this out, but it was unnecessary in R18.  
- **Alternative Paths:** The trajectory does not confirm whether `split_intersections` or `trace_rooms` are required for `build_wall_footprints` (they were not used in R18).  

**Observations from R18:**  
- `walls_with_openings` was produced after `cut_openings`, which consumed 1 work unit and 1 call.  
- Publication succeeded only after all required artifacts (including `door_positions`) were confirmed in `available_outputs`.  

**Note:** A single trajectory does not establish universal dependencies. For example, `resolve_door_positions` might be optional if no openings are scheduled, but this case assumes openings were required.
