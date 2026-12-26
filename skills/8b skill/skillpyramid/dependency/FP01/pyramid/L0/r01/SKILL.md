---
name: dependency-fp01-r01
description: |
  Provisional Skill: Door Position Resolution via Assembled Plan Calibration
---

### Provisional Skill: Door Position Resolution via Assembled Plan Calibration  
**Supported Rule**: To deliver `door_positions`, calibrate both fragments (`calibrate_east_sheet`, `calibrate_west_sheet`), stitch them into an assembled plan (`stitch_sheets`), extract and split wall axes (`extract_wall_axes`, `split_intersections`), weld endpoints into a network (`weld_endpoints`), and resolve door positions using the network (`resolve_door_positions`).  
**Applicability**: Valid when starting stock includes `east_metric` and `source_sheets`, and the target requires `door_positions` derived from fragmented drawings.  
**Observations**:  
- Trajectory R01 confirms this sequence produces `door_positions` successfully (step 6, `process_score` = 1.0).  
- Intermediate outputs (`assembled_plan`, `wall_network`) are critical for resolving door positions.  
**Untested Possibility**: Alternative paths (e.g., bypassing `stitch_sheets` via direct calibration) may exist but are not validated here.  
**Evidence Rules Out**: Reordering steps (e.g., resolving doors before assembling sheets) would fail due to missing dependencies (e.g., `assembled_plan` is required for `resolve_door_positions`).  
**Note**: This sequence does not establish an "always" rule but provides a validated pathway for similar tasks.
