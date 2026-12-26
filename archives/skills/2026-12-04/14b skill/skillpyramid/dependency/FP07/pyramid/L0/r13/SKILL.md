---
name: dependency-fp07-r13
description: |
  Provisional Skill: Room Floor Slab Generation
---

### Provisional Skill: Room Floor Slab Generation

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, first weld wall endpoints into a network (`weld_endpoints`), then construct wall footprints (`build_wall_footprints`), trace room boundaries (`trace_rooms`), and finally generate floor slabs (`build_floor_slabs`). This sequence was confirmed in trajectory **R13**, where these steps produced the required `floor_slabs` output and succeeded on submission.

**Applicability:**  
This rule applies when the starting inventory includes pre-calibrated fragments (`assembled_plan`, `split_axes`, `wall_axes`) and the task requires floor slabs for enclosed spaces. The steps assume wall structure data is already processed (e.g., no need to recalibrate sheets or extrude walls).

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` be bypassed if room boundaries are inferred from `wall_network` directly?  
- **Evidence-Ruled-Out Case:** No need to calibrate east/west sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitch fragments (`stitch_sheets`) in this task, as `assembled_plan` was already present in starting_stock.  

**Caveat:** A single trajectory cannot confirm universal dependencies. Alternative paths (e.g., using `extrude_walls` → `cut_openings`) might exist for different configurations.
