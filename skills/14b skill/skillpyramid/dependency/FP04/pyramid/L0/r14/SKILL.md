---
name: dependency-fp04-r14
description: |
  Provisional Skill: Wall Opening Preparation Workflow
---

### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rules:**  
- To deliver `walls_with_openings`, **`cut_openings`** must be preceded by:  
  1. **`extrude_walls`** (to generate `wall_solids`)  
  2. **`resolve_door_positions`** (to locate openings in model coordinates)  
- **`trace_rooms`** is optional but may aid in contextualizing wall boundaries before resolving door positions.  
- **`publish`** is valid only when `walls_with_openings` is confirmed in inventory.  

**Applicability:**  
This sequence applies when starting_stock includes `wall_footprints` and `wall_network` (as in R14). The required output `walls_with_openings` depends on `wall_solids` (from `extrude_walls`), which is not present in starting_stock.  

**Unresolved Cases:**  
- Untested: Whether `trace_rooms` or `build_wall_footprints` could be omitted if `wall_network` suffices for `extrude_walls`.  
- Ruled out: Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) are unnecessary here, as `metric_mosaic` is already in starting_stock.  

**Trajectory Evidence:**  
- R14 successfully used `extrude_walls` → `resolve_door_positions` → `cut_openings` to achieve `walls_with_openings` (steps 1–4).  
- Inspection of available_outputs confirmed prerequisites for each step (e.g., `wall_solids` enabled `resolve_door_positions`).  

**Alternative Explanations:**  
Other workflows (e.g., using `build_wall_footprints` instead of `wall_network`) are not ruled out but untested in this instance.
