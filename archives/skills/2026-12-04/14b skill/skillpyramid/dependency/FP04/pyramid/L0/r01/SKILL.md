---
name: dependency-fp04-r01
description: |
  Provisional Skill: Door Position Resolution Workflow
---

### Provisional Skill: Door Position Resolution Workflow

**Supported Rules:**
- To resolve door positions in model coordinates (`door_positions`), the following sequence is effective:
  1. **Calibrate the assembled drawing** (`calibrate_mosaic`) to align the plan.
  2. **Extract wall axes** (`extract_wall_axes`) to identify structural lines.
  3. **Split axes at intersections** (`split_intersections`) to refine geometry.
  4. **Weld endpoints into a wall network** (`weld_endpoints`) to form continuous walls.
  5. **Trace enclosed rooms** (`trace_rooms`) to define boundaries.
  6. **Resolve door positions** (`resolve_door_positions`) using the processed data.

**Applicability:**
- This workflow was successful in **trajectory R01** for target `door_positions`, leveraging dependencies on `assembled_plan` (from starting stock) and intermediate outputs like `wall_network` and `room_boundaries`.

**Unresolved Cases:**
- **Untested possibilities**: Could `calibrate_east_sheet`/`calibrate_west_sheet` replace `calibrate_mosaic` if fragments were unaligned? Not ruled out here.
- **Evidence rules out**: Direct use of `source_sheets` without calibration (`calibrate_mosaic`) or welding (`weld_endpoints`) to resolve door positions, as these steps were critical in this case.

**Caveat:**  
A single trajectory cannot confirm this is the *only* valid sequence. Alternative paths (e.g., reordering `split_intersections` and `weld_endpoints`) remain plausible but untested.
