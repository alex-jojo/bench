---
name: dependency-fp12-r05
description: |
  Provisional Skill: Wall Model Assembly Workflow
---

### Provisional Skill: Wall Model Assembly Workflow

**Supported Rules:**
- To deliver `walls_with_openings`, the sequence **`extrude_walls` → `resolve_door_positions` → `cut_openings`** is required.  
  - *Observation R05*: These steps were executed in order, producing `wall_solids`, `door_positions`, and finally `walls_with_openings` (confirmed in `available_outputs` before `publish`).  
- `extrude_walls` depends on prior wall network data (e.g., `wall_footprints`, `wall_network` in `starting_stock`).  
  - *Observation R05*: `wall_footprints` and `wall_network` were present in `starting_stock`, enabling `extrude_walls` without prior calibration or stitching steps.  

**Applicability:**  
- This workflow applies when `wall_footprints`/`wall_network` are pre-existing (as in R05) and the target is `walls_with_openings`.  
- No need to repeat prior steps (e.g., `stitch_sheets`, `calibrate_mosaic`) if their outputs are already in `starting_stock`.  

**Unresolved Cases:**  
- **Untested possibility**: Could `resolve_door_positions` precede `extrude_walls` if door positions are precomputed?  
  - *Evidence*: R05 required `resolve_door_positions` after `extrude_walls`, but this may not be universally necessary.  
- **Evidence rules out**: Repeating `extrude_walls` or `cut_openings` (as they void the candidate).  

**Alternative Explanations Preserved:**  
- The `starting_stock` may have included intermediate outputs (e.g., `wall_network`) from prior unobserved steps (e.g., `weld_endpoints`).  
- A single trajectory (R05) does not confirm that `resolve_door_positions` is strictly required for `cut_openings` in all cases.  

**Trajectory Reference:**  
- R05 confirmed the sequence `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` with `task_success = true`.
