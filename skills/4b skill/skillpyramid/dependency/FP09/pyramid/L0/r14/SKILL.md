---
name: dependency-fp09-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The required output `walls_with_openings` is achieved by sequentially processing `split_intersections`, `weld_endpoints`, `resolve_door_positions`, `trace_rooms`, `build_wall_footprints`, `extrude_walls`, and finally `cut_openings`. These steps are validated by the trajectory, where each intermediate output (e.g., `split_axes`, `wall_network`, `door_positions`, `wall_solids`) is reused in subsequent steps. The final `cut_openings` operation produces the required artifact, confirmed by the `publication_accepted` outcome.  

**Supported Rules:**  
1. **Dependency Chain:** `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
2. **Single-Use Processing:** No repeated operations (e.g., `split_intersections` was used once, as required).  
3. **Inventory Reuse:** All intermediate outputs (e.g., `split_axes`, `wall_network`) are explicitly reused in subsequent steps.  

**Untested Possibility:**  
Alternative sequences (e.g., skipping `split_intersections` or reordering `trace_rooms`/`build_wall_footprints`) might still produce `walls_with_openings`, but the trajectory’s success does not rule out such paths.  

**Resolved Case:**  
The trajectory rules out using `calibrate_east_sheet` or `calibrate_west_sheet` (unused in the steps) for this task, as the required output is derived from internal processing rather than fragment calibration.  

**Unresolved Case:**  
The role of `assembled_plan` (from starting stock) in the process is not explicitly tied to any step, leaving open the possibility it could influence `walls_with_openings` indirectly (e.g., via `stitch_sheets` not being used).
