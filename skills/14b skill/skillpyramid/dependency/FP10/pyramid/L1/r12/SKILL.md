---
name: dependency-fp10-r12
description: |
  Provisional Skill: Wall Opening Preparation Workflow with Reused Prerequisites
---

### Provisional Skill: Wall Opening Preparation Workflow with Reused Prerequisites

**Supported Rule:**  
To deliver *walls_with_openings*, the sequence **[reuse skill: wall-network-and-door-position-preparation | when: wall network and door positions required | provides: wall_network and door_positions]** → **build_wall_footprints → extrude_walls → cut_openings** is required. This chain ensures wall geometry is defined (via footprints), extended to full height (via extrusion), and then openings are cut based on pre-registered door positions.

**Applicability:**  
- **Observed Conditions (Trajectory R12):**  
  - Starting stock now includes `assembled_plan` and `wall_axes` (prerequisites for wall-network preparation).  
  - `build_wall_footprints` creates wall footprints, which are extruded into `wall_solids`.  
  - `cut_openings` uses `wall_solids` and `door_positions` (from shared skill) to produce `walls_with_openings`.  
  - Submission via `publish` succeeds only after `walls_with_openings` is confirmed.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `weld_endpoints` or `split_intersections` could be omitted if wall networks are already topologically complete (not required here).  
- **Ruled Out:**  
  - Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) are unnecessary, as `metric_mosaic` and `assembled_plan` are already in starting_stock.  
  - `trace_rooms` and `stitch_sheets` are irrelevant to the wall-opening workflow, as room boundaries and sheet registration are not prerequisites for `walls_with_openings`.  

**Alternative Explanations Preserved:**  
- The success of `build_wall_footprints` might depend on unobserved preprocessing (e.g., `weld_endpoints`).  
- `extrude_walls` could theoretically use alternative inputs (e.g., `wall_axes` instead of `wall_footprints`), but this was not tested.  

**Trajectory Evidence:**  
- R12 confirmed the workflow **[reuse skill: wall-network-and-door-position-preparation | ...]** → `build_wall_footprints` → `extrude_walls` → `cut_openings` achieved the target.  
- No evidence supports reordering these steps or substituting tools.
