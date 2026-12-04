---
name: dependency-fp04-r05
description: |
  Provisional Skill: **Cutting Scheduled Openings in Wall Solids**
---

### Provisional Skill: **Cutting Scheduled Openings in Wall Solids**

**Supported Rule:**  
If the required deliverable is `walls_with_openings` and `wall_solids` are already present in the inventory (as in trajectory R05), then:  
1. **Resolve door positions** (`resolve_door_positions`) to define opening locations.  
2. **Cut openings** (`cut_openings`) using the resolved positions to produce `walls_with_openings`.  

**Applicability:**  
- Observed in trajectory R05, where `wall_solids` were in starting_stock, and `resolve_door_positions` → `cut_openings` sufficed to meet the target.  
- Assumes `wall_solids` are pre-existing (e.g., via prior `extrude_walls` or starting_stock).  

**Unresolved Cases:**  
- **Untested:** Whether `cut_openings` can bypass `resolve_door_positions` if openings are pre-defined in `wall_solids` (e.g., via `build_wall_footprints`).  
- **Evidence Rules Out:** No need to rerun `extrude_walls` or `build_wall_footprints` if `wall_solids` are already confirmed.  

**Alternative Explanations:**  
- `trace_rooms` (step 1 in R05) may have been redundant for this task, but it did not interfere with success.  
- The `door_positions` output might be implicitly derived from `wall_network` or `split_axes` in other scenarios.  

**Caveat:**  
A single trajectory cannot confirm that `resolve_door_positions` is *always* required for `walls_with_openings`. Alternative workflows (e.g., pre-defined openings in `wall_solids`) remain plausible.
